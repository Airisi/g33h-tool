# controllers/main_controller.py
import json
import os
import threading

class MainController:
    """
    主控制器
    ----------
    管理业务逻辑：
    - SSH 连接
    - 保存/加载配置
    """

    CONFIG_FILE = "ssh_config.json"

    def __init__(self, view=None):
        self.view = view
        self.ssh = None  # SSHService

    def set_view(self, view):
        self.view = view

    def set_ssh(self, ssh):
        self.ssh = ssh

    # ===== SSH 连接逻辑 =====
    def connect_device(self, host, username, password, port=22):
        if not self.ssh:
            raise RuntimeError("SSHService 未设置")

        device_info = {
            "host": host,
            "port": port,
            "username": username,
            "password": password
        }

        # 配置 SSHService
        self.ssh.setup(**device_info)

        # 异步连接，避免阻塞 UI
        def _connect():
            try:
                self.ssh.connect()
                # 连接成功后保存配置
                self.save_ssh_config(device_info)
            except Exception as e:
                if self.view:
                    self.view.on_ssh_error(str(e))

        t = threading.Thread(target=_connect, daemon=True)
        t.start()

    # ===== 配置管理 =====
    def save_ssh_config(self, device_info):
        try:
            with open(self.CONFIG_FILE, "w") as f:
                json.dump(device_info, f)
        except Exception as e:
            print("保存 SSH 配置失败:", e)

    def load_ssh_config(self):
        if os.path.exists(self.CONFIG_FILE):
            try:
                with open(self.CONFIG_FILE, "r") as f:
                    return json.load(f)
            except Exception as e:
                print("加载 SSH 配置失败:", e)
        return None
