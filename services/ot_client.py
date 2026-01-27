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


class OTClient(QObject):
    """
    OT 协议 TCP 客户端（控制通道）
    """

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

        self.reconnect_count = 0
        self.reconnect_count_max = 0   # 0 = 无限重连

        # ================= 心跳 =================
        self._hb_timer = QTimer(self)
        self._hb_timer.timeout.connect(self._send_heartbeat)
        self._hb_nHeartBeat = 0

        # ================= 接收缓存 =================
        self._recv_buf = bytearray()
        self._packet_index = 0
        self.msgid_send = 0

        # ================= 回调 =================
        self.on_connected = None
        self.on_disconnected = None
        self.on_reconnecting = None

        # ================= 重连定时器 =================
        self._reconnect_timer = QTimer(self)
        self._reconnect_timer.setInterval(RECONNECT_INTERVAL)
        self._reconnect_timer.timeout.connect(self._reconnect_once)

    # ==========================================================
    # 外部接口
    # ==========================================================

    def connect(self, ip: str):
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
            f"<connect>"
            f"<ip>{dev_ip}</ip>"
            f"<permission dt=\"UInt32\">0x010000</permission>"
            f"</connect>"
        ).encode("utf-8")

        self._send_packet(0x0001, xml, ENCODING_XML)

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

        if callable(self.on_reconnecting):
            self.on_reconnecting(self.reconnect_count)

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

        if callable(self.on_disconnected):
            self.on_disconnected(reason)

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

        self._handle_disconnect("TCP disconnected")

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

                    if callable(self.on_disconnected):
                        self.on_disconnected("申请控制权失败：" + err)

                elif ptype == 0x20:
                    # 申请控制权成功
                    self._stop_reconnect()
                    if callable(self.on_connected):
                        self.on_connected()

            self.packet_received.emit(head, payload)
