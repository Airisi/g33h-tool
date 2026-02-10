"""
ot_client.py

OT 协议 TCP 客户端
包含：
- TCP 建立 / 断开
- 心跳包
- OTSP 报文收发
- 控制权申请
- 自动重连
"""

import struct
import xml.etree.ElementTree as ET

from PySide6.QtCore import QObject, QTimer, Signal
from PySide6.QtNetwork import QTcpSocket, QAbstractSocket


# ======================
# 协议常量
# ======================

ENCODING_RAW = 0
ENCODING_XML = 1

ONLLY_OTSERVICE_PORT = 5080
HEARTBEAT_INTERVAL = 2000        # ms
RECONNECT_INTERVAL = 5000        # ms

OTSP_HEAD_FMT = "<cBBBHHII"
OTSP_HEAD_SIZE = struct.calcsize(OTSP_HEAD_FMT)


class OnllyTcpClient(QObject):
    """
    OT 协议 TCP 客户端（控制通道）
    """

    connected = Signal()
    disconnected = Signal(str)
    reconnecting = Signal(int)
    packet_received = Signal(tuple, bytes)
    log_signal = Signal(str, str)

    def __init__(self, parent=None):
        super().__init__(parent)

        # ================= TCP =================
        self.socket = QTcpSocket(self)
        self.socket.readyRead.connect(self._on_ready_read)
        self.socket.connected.connect(self._on_connected_internal)
        self.socket.disconnected.connect(self._on_socket_disconnected)

        # ================= 状态 =================
        self.server_ip = None
        self._manual_close = False
        self._reconnect_running = False
        self.has_control = False

        self.reconnect_count = 0
        self.reconnect_count_max = 360   # 0 = 无限重连

        # ================= 心跳 =================
        self._hb_timer = QTimer(self)
        self._hb_timer.timeout.connect(self._send_heartbeat)
        self._hb_nHeartBeat = 0

        # ================= 接收缓存 =================
        self._recv_buf = bytearray()
        self._packet_index = 0
        self.msgid_send = 0

        # ================= 重连定时器 =================
        self._reconnect_timer = QTimer(self)
        self._reconnect_timer.setInterval(RECONNECT_INTERVAL)
        self._reconnect_timer.timeout.connect(self._reconnect_once)

    # ==========================================================
    # 外部接口
    # ==========================================================

    def _connect(self, ip: str):
        self.server_ip = ip
        self._manual_close = False

        if self.is_connected():
            return

        if not self._reconnect_running:
            self._start_reconnect()

    def disconnect(self):
        self._manual_close = True
        self._stop_reconnect()

        self._hb_timer.stop()

        if self.socket.state() != QAbstractSocket.UnconnectedState:
            self.socket.abort()

    def is_connected(self) -> bool:
        return self.socket.state() == QAbstractSocket.ConnectedState

    # ==========================================================
    # 业务接口
    # ==========================================================

    def apply_control(self, dev_ip: str):
        if not self.is_connected():
            return
        xml = (
            f'<connect>\n'
            f'<ip>{dev_ip}</ip>\n'
            f'<permission dt="UInt32">0x010000</permission>\n'
            f'</connect>'
        ).encode("utf-8")

        self._send_packet(0x0001, xml, ENCODING_XML)

    def send_test_config(self, config_xml: str | None = None):
        """
        发送测试配置 XML
        """
        if config_xml:
            xml = config_xml.encode("utf-8")
        else:
            xml = (
            """<config>
                <param id="Ua">
                <param id="SignalType" dt="Int32">196609</param>
                <param id="Primary" name="PT一次值" unit="V" dt="float">100000</param>
                <param id="Secondary" name="PT二次值" unit="V" dt="float">100</param>
                <param id="xxhIn" unit="mV" name="小信号：低值侧" dt="float">1000</param>
                <param id="xxhOut" unit="V" name="小信号：高值侧" dt="float">1</param>
                </param>
                <param id="Ub">
                <param id="SignalType" dt="Int32">196609</param>
                <param id="Primary" name="PT一次值" unit="V" dt="float">100000</param>
                <param id="Secondary" name="PT二次值" unit="V" dt="float">100</param>
                <param id="xxhIn" unit="mV" name="小信号：低值侧" dt="float">1000</param>
                <param id="xxhOut" unit="V" name="小信号：高值侧" dt="float">1</param>
                </param>
                <param id="Uc">
                <param id="SignalType" dt="Int32">196609</param>
                <param id="Primary" name="PT一次值" unit="V" dt="float">100000</param>
                <param id="Secondary" name="PT二次值" unit="V" dt="float">100</param>
                <param id="xxhIn" unit="mV" name="小信号：低值侧" dt="float">1000</param>
                <param id="xxhOut" unit="V" name="小信号：高值侧" dt="float">1</param>
                </param>
                <param id="Ia">
                <param id="SignalType" dt="Int32">196609</param>
                <param id="Primary" name="CT一次值" unit="A" dt="float">1000</param>
                <param id="Secondary" name="CT二次值" unit="A" dt="float">1</param>
                <param id="xxhIn" unit="mV" name="小信号：低值侧" dt="float">60</param>
                <param id="xxhOut" unit="A" name="小信号：高值侧" dt="float">1000</param>
                </param>
                <param id="Ib">
                <param id="SignalType" dt="Int32">196609</param>
                <param id="Primary" name="CT一次值" unit="A" dt="float">1000</param>
                <param id="Secondary" name="CT二次值" unit="A" dt="float">1</param>
                <param id="xxhIn" unit="mV" name="小信号：低值侧" dt="float">60</param>
                <param id="xxhOut" unit="A" name="小信号：高值侧" dt="float">1000</param>
                </param>
                <param id="Ic">
                <param id="SignalType" dt="Int32">196609</param>
                <param id="Primary" name="CT一次值" unit="A" dt="float">1000</param>
                <param id="Secondary" name="CT二次值" unit="A" dt="float">1</param>
                <param id="xxhIn" unit="mV" name="小信号：低值侧" dt="float">60</param>
                <param id="xxhOut" unit="A" name="小信号：高值侧" dt="float">1000</param>
                </param>
                </config>
                """
            ).encode("utf-8")

        self._send_packet(0x0009, xml, ENCODING_XML)

    def test_ui_start_default(self, ui_params_user: dict | None = None):
        """
        默认初始化启动函数：
        - 全部电压/电流通道幅值为 0
        - 角度 0
        - 频率 50Hz
        - 全部开入和开出量为 0
        - 可选 ui_params_user 覆盖部分通道
        """
        # 所有电压/电流通道
        voltage_channels = ["Ua","Ub","Uc","Ux","Uy","Uz","Uu","Uv","Uw","Ur","Us","Ut"]
        current_channels = ["Ia","Ib","Ic","Ix","Iy","Iz","Iu","Iv","Iw","Ir","Is","It"]

        # UI 参数全部置 0 / 50
        ui_params = {ch: {"Mag":0, "Ang":0, "Fre":50, "IsDC":0} for ch in voltage_channels + current_channels}

        # 如果有 ui_params_user，覆盖默认 ui_params
        if ui_params_user:
            for ch, val in ui_params_user.items():
                if ch in ui_params:
                    ui_params[ch].update(val)

        # 开入选择全部置 0
        bin_select = {"A":0,"B":0,"C":0,"R":0,"a":0,"b":0,"c":0,"r":0}

        # 开出量全部置 0
        bouts = {i:0 for i in range(16)}

        # 调用 test_ui_start 发送
        self.test_ui_start(ui_params, bin_select, bouts)

    def test_ui_start(
            self,
            ui_params: dict,
            bin_select: dict | None = None,
            bouts: dict | None = None,
            autostop: int = 0,
            heavy_mode: int = 0,
            highv_mode: int = 0
    ):
        """
        初始化发送：必须包含 ui_params，bin_select 和 bouts 可为空

        ui_params: 电压/电流参数

            格式： {
                    "Ua": {"Mag":0,"Ang":0,"Fre":50,"IsDC":0},
                    "Ub": {...},
                    "Ia": {...}
                  }
            可选通道：
                电压：Ua Ub Uc Ux Uy Uz Uu Uv Uw Ur Us Ut
                电流：Ia Ib Ic Ix Iy Iz Iu Iv Iw Ir Is It

        bin_select: 开入选择
            格式： {"A":1,"B":1,"C":1,"R":0,"a":0,"b":0,"c":0,"r":0}

        bouts: 开出量
            格式： {0:0, 1:1, 2:0, ...,15:0}

        autostop, heavy_mode, highv_mode: 控制标志
        """
        ui_xml = self._build_ui_para(ui_params)

        # 仅当 bin_select 或 bouts 有值时生成 CtrlPara
        ctrl_xml = ""
        if bin_select is not None or bouts is not None:
            ctrl_xml = self._build_ctrl_para(bin_select or {}, bouts or {})

        xml = (
            '<module clsid="Test.UI" name="电压电流（12U12I）" xmlns:o="optional">\n'
            '<params>\n'
            f'{ui_xml}'
            f'{ctrl_xml}'
            '</params>\n'
            f'<AutoStop dt="Int32">{autostop}</AutoStop>\n'
            f'<HeavyMode dt="Int32">{heavy_mode}</HeavyMode>\n'
            f'<HighVMode dt="Int32">{highv_mode}</HighVMode>\n'
            '</module>\n'
        ).encode("utf-8")

        self._send_packet(0x0002, xml, ENCODING_XML)

    def test_ui_update(
            self,
            ui_params: dict | None = None,
            bin_select: dict | None = None,
            bouts: dict | None = None
    ):
        """
        运行中更新：仅允许 UIPara / CtrlPara

        ui_params: 电压/电流参数
        bin_select: 开入选择
        bouts: 开出量
        """
        xml = ""

        if ui_params:
            xml += self._build_ui_para(ui_params)

        if bin_select or bouts:
            xml += self._build_ctrl_para(bin_select, bouts)

        if not xml:
            return

        xml = (
            '<params>\n'
            f'{xml}'
            '</params>\n'
        ).encode("utf-8")

        self._send_packet(0x0004, xml, ENCODING_XML)

    def test_stop(self):
        """
        发送停止测试命令
        """
        self._send_packet(0x0003, b"", ENCODING_XML)

    # ==========================================================
    # 底层 XML 构建
    # ==========================================================
    @staticmethod
    def _build_ui_para(ui_params: dict) -> str:
        """
        生成 UIPara（电压 / 电流）

        ui_params 格式：
        {
            "Ua": {"Mag":0,"Ang":0,"Fre":50,"IsDC":0},
            "Ub": {...},
            "Ia": {...}
        }

        可选通道：
            电压：Ua Ub Uc Ux Uy Uz Uu Uv Uw Ur Us Ut
            电流：Ia Ib Ic Ix Iy Iz Iu Iv Iw Ir Is It
        """
        body = ""
        for ch, p in ui_params.items():
            body += (
                f'<param id="{ch}">\n'
                f'<param id="Mag" dt="float">{p["Mag"]}</param>\n'
                f'<param id="Ang" dt="float">{p["Ang"]}</param>\n'
                f'<param id="Fre" dt="float">{p["Fre"]}</param>\n'
                f'<param id="IsDC" dt="Int32">{p["IsDC"]}</param>\n'
                f'</param>\n'
            )

        xml = (
            '<param id="UIPara">\n'
            f'{body}'
            '</param>\n'
        )

        return xml

    @staticmethod
    def _build_bin_select(bin_select: dict, bin_and_or: int = 1, bin_sure_time: float = 0.015) -> str:
        """
        生成开入选择 XML

        bin_select 格式：
        {"A":1,"B":1,"C":1,"R":0,"a":0,"b":0,"c":0,"r":0}
        """
        # 拼接每个开入
        select_body = ""
        for k, v in bin_select.items():
            select_body += f'  <param id="{k}" dt="Int32">{v}</param>\n'

        xml = (
            '<param id="BinSelect">\n'
            f'{select_body}'
            '</param>\n'
            f'<param id="BinAndOr" dt="Int32">{bin_and_or}</param>\n'
            f'<param id="BinSureTime" dt="float">{bin_sure_time}</param>\n'
        )

        return xml

    @staticmethod
    def _build_bouts(bouts: dict) -> str:
        """
        生成开出量 XML

        bouts 格式：
        {0:0, 1:1, 2:0, ...,15:0}
        """
        body = ""
        for k, v in bouts.items():
            body += f'  <param id="{k}" dt="Int32">{v}</param>\n'

        xml = f'<param id="Bouts">\n{body}</param>\n'
        return xml

    def _build_ctrl_para(self, bin_select: dict | None = None,
                        bouts: dict | None = None) -> str:
        """
        生成 CtrlPara，可只包含部分控制项
        """
        xml = ""
        if bin_select:
            xml += self._build_bin_select(bin_select)
        if bouts:
            xml += self._build_bouts(bouts)

        if not xml:
            xml = (
                '<param id="CtrlPara" name="试验控制">\n'
                f'{xml}'
                '</param>\n'
            )
        return xml

    # ==========================================================
    # 自动重连
    # ==========================================================

    def _start_reconnect(self):
        self._reconnect_running = True
        self.reconnect_count = 0

        self._reconnect_timer.start()
        self._reconnect_once()

    def _stop_reconnect(self):
        self._reconnect_running = False
        self._reconnect_timer.stop()

    def _reconnect_once(self):
        if not self._reconnect_running:
            return

        if self.reconnect_count_max and \
                self.reconnect_count >= self.reconnect_count_max:
            self._stop_reconnect()
            return

        self.reconnect_count += 1

        self.reconnecting.emit(self.reconnect_count)

        # 关键修复点：只在必要时 abort
        if self.socket.state() != QAbstractSocket.UnconnectedState:
            self.socket.abort()

        self.socket.connectToHost(self.server_ip, ONLLY_OTSERVICE_PORT)

    # ==========================================================
    # 断线处理（统一入口）
    # ==========================================================

    def _handle_disconnect(self, reason: str):
        if self._manual_close or self._reconnect_running:
            return

        self._hb_timer.stop()

        self.log_signal.emit("warning", f"OT TCP 断开：{reason}")

        self.on_disconnected.emit(reason)

        self._start_reconnect()

    # ==========================================================
    # Socket 信号
    # ==========================================================

    def _on_connected_internal(self):
        self._packet_index = 0
        self._hb_nHeartBeat = 0
        self._recv_buf.clear()

        # 申请控制权
        self.apply_control(self.server_ip)

        # 发送心跳包
        self._hb_timer.start(HEARTBEAT_INTERVAL)

    def _on_socket_disconnected(self):
        if self._manual_close:
            return

        if self._reconnect_running:
            return

        self._handle_disconnect("Tcp server is disconnected.")

    # ==========================================================
    # 心跳
    # ==========================================================

    def _send_heartbeat(self):
        if not self.is_connected():
            return

        self._send_packet(0xFFFF, b"", ENCODING_XML)
        self._hb_nHeartBeat += 1

        if self._hb_nHeartBeat > 3:
            self.log_signal.emit("error", "心跳超时")
            self._handle_disconnect("heartbeat timeout")

    # ==========================================================
    # 底层收发
    # ==========================================================

    def _send_packet(self, msgid: int, payload: bytes, encoding: int):
        head = struct.pack(
            OTSP_HEAD_FMT,
            b'X',
            0x01,
            0x00,
            encoding,
            self._packet_index,
            msgid,
            len(payload),
            0
        )
        # print("\n")
        # print(payload)
        self._packet_index = (self._packet_index + 1) & 0xFFFF
        self.socket.write(head + payload)
        self.socket.flush()

        if msgid != 0xFFFF:
            self.msgid_send = msgid

    def _on_ready_read(self):
        self._recv_buf += self.socket.readAll().data()

        while len(self._recv_buf) >= OTSP_HEAD_SIZE:
            head = struct.unpack(
                OTSP_HEAD_FMT,
                self._recv_buf[:OTSP_HEAD_SIZE]
            )

            synf, version, ptype, encoding, pindx, msgid, dsize, reserve = head

            if synf != b'X':
                self._recv_buf.clear()
                self.log_signal.emit("error", "同步字错误")
                self._handle_disconnect("sync error")
                return

            total_len = OTSP_HEAD_SIZE + dsize
            if len(self._recv_buf) < total_len:
                return

            payload = bytes(self._recv_buf[OTSP_HEAD_SIZE:total_len])
            self._recv_buf = self._recv_buf[total_len:]

            # 心跳 / PPS
            if msgid in (0xFFFF, 1012):
                self._hb_nHeartBeat = 0
                continue

            if msgid == 1011:
                continue

            if msgid == 1:
                if ptype == 0x40:
                    payload_text = payload.decode("utf-8", errors="ignore")
                    root = ET.fromstring(payload_text)
                    err = root.findtext("error", default="unknown")

                    self.disconnected.emit("申请控制权失败：" + err)

                elif ptype == 0x20:
                    # 申请控制权成功
                    self._stop_reconnect()
                    self.send_test_config()
                    self.connected.emit()

            self.packet_received.emit(head, payload)
