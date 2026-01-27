import paramiko
import socket
import threading
import time

class SSHService:
    """
    - 每秒检测 SSH 可用性
    - 自动重连
    - TCP keepalive
    """

    def __init__(
            self,
            host = None,
            username = None,
            password = None,
            port = 22,
            timeout=10,
            heartbeat_interval=1,  # 应用层心跳
            reconnect_interval=3,
            max_reconnect=0,  # 0 表示无限重连
    ):
        self.host = host
        self.port = port
        self.username = username
        self.password = password
        self.timeout = timeout

        self.heartbeat_interval = heartbeat_interval
        self.reconnect_interval = reconnect_interval
        self.max_reconnect = max_reconnect

        self.client = None
        self.transport = None

        self._monitor_running = False
        self._reconnect_running = False
        self._manual_close = False

        # 回调接口
        self.on_connected = None
        self.on_disconnected = None
        self.on_reconnecting = None

    def setup(self, host, username, password):
        self.host = host
        self.username = username
        self.password = password

    # ----------------- 外部接口 -----------------
    def connect(self):
        """点击连接，立即进入自动重连循环"""
        if self.is_connected():
            return
        self._manual_close = False
        if not self._reconnect_running:
            self._start_reconnect()

    def execute(self, command, timeout=None):
        if not self.is_connected():
            raise ConnectionError("SSH not connected")
        try:
            stdin, stdout, stderr = self.client.exec_command(command, timeout=timeout)
            out = stdout.read().decode(errors="ignore")
            err = stderr.read().decode(errors="ignore")
            return out, err
        except (paramiko.SSHException, socket.error) as e:
            self._handle_disconnect(e)
            raise ConnectionError("SSH disconnected during execute")

    def close(self):
        """手动关闭，阻止自动重连"""
        self._manual_close = True
        self._monitor_running = False
        self._reconnect_running = False
        if self.client:
            try:
                if self.is_connected():
                    self.client.close()
            finally:
                self._invalidate()

    def is_connected(self, check_banner=True):
        """
        判断当前 SSH 是否处于有效连接状态

        check_banner: 是否额外通过 TCP 端口和 banner 检测主机可达（开销稍大）
        """
        # 如果允许，快速检测主机 TCP + banner
        if check_banner:
            if not self._is_host_reachable():
                return False

        # Transport 层判断
        if self.transport and self.transport.is_active():
            return True

        return False

    # ----------------- 内部实现 -----------------
    def _is_host_reachable(self, timeout=0.5):
        try:
            sock = socket.create_connection((self.host, self.port), timeout=timeout)
            sock.close()
            return True
        except OSError:
            return False

    def _do_connect(self):
        self.client = paramiko.SSHClient()
        self.client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        self.client.connect(
            hostname=self.host,
            port=self.port,
            username=self.username,
            password=self.password,
            timeout=self.timeout,
            banner_timeout=10,
            auth_timeout=10,
            look_for_keys=False,
            allow_agent=False
        )
        self.transport = self.client.get_transport()
        if self.transport:
            self.transport.set_keepalive(30)  # TCP 层 keepalive

    def _start_monitor(self):
        self._monitor_running = True
        t = threading.Thread(target=self._monitor_loop, daemon=True)
        t.start()

    def _monitor_loop(self):
        """应用层心跳，每 heartbeat_interval 执行 echo 检测连接"""
        while self._monitor_running:
            time.sleep(self.heartbeat_interval)
            if not self.is_connected():
                self._handle_disconnect("transport inactive")
                break
            try:
                # 高实时心跳
                stdin, stdout, stderr = self.client.exec_command("echo 1", timeout=5)
                stdout.read()
            except Exception as e:
                self._handle_disconnect(f"heartbeat failed: {e}")
                break

    def _handle_disconnect(self, reason):
        """统一断开处理"""
        if self._manual_close or self._reconnect_running:
            return
        self._monitor_running = False
        self._invalidate()
        if callable(self.on_disconnected):
            self.on_disconnected(reason)
        self._start_reconnect()

    def _start_reconnect(self):
        self._reconnect_running = True
        t = threading.Thread(target=self._reconnect_loop, daemon=True)
        t.start()

    def _reconnect_loop(self):
        attempt = 0
        while self._reconnect_running:
            if self.max_reconnect and attempt >= self.max_reconnect:
                break
            attempt += 1
            if callable(self.on_reconnecting):
                self.on_reconnecting(attempt)
            # 网络不可达则等待
            if not self._is_host_reachable():
                time.sleep(self.reconnect_interval)
                continue
            try:
                self._do_connect()
                self._reconnect_running = False
                self._start_monitor()
                if callable(self.on_connected):
                    self.on_connected()
                return
            except (paramiko.SSHException, socket.error, ConnectionResetError):
                time.sleep(self.reconnect_interval)

    def _invalidate(self):
        self.client = None
        self.transport = None
