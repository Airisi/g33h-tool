# utils/config_manager.py
import os
import sys
import json
from pathlib import Path

APP_NAME = "CalibrationTool"


def get_config_path() -> Path:
    """
    获取系统全局配置文件路径，如果目录不存在会自动创建。

    返回:
        Path: 完整配置文件路径，如：
              - Windows: C:/Users/用户名/AppData/Roaming/CalibrationTool/device_config.json
              - macOS: /Users/用户名/Library/Application Support/CalibrationTool/device_config.json
              - Linux: /home/用户名/.config/CalibrationTool/device_config.json
    """
    if os.name == "nt":  # Windows
        base = Path(os.getenv("APPDATA", Path.home() / "AppData/Roaming"))
    elif sys.platform == "darwin":  # macOS
        base = Path.home() / "Library" / "Application Support"
    else:  # Linux/Unix
        base = Path.home() / ".config"

    path = base / APP_NAME
    path.mkdir(parents=True, exist_ok=True)
    return path / "device_config.json"


def save_device_config(device_type: str, device_info: dict, path: Path | None = None) -> None:
    """
    保存设备配置到 JSON 文件

    参数:
        device_type: "ssh" / "ot" 等
        device_info: 字典，包含 host/ip、用户名、密码等
        path: 配置文件路径，默认使用 get_config_path()
    """
    if path is None:
        path = get_config_path()

    config = {}
    if path.exists():
        try:
            with open(path, "r", encoding="utf-8") as f:
                config = json.load(f)
        except Exception:
            pass  # 文件为空或损坏，忽略

    config[device_type] = device_info

    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(config, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f"保存 {device_type} 配置失败: {e}")


def load_device_config(device_type: str, path: Path | None = None) -> dict | None:
    """
    读取设备配置

    参数:
        device_type: "ssh" / "ot" 等
        path: 配置文件路径，默认使用 get_config_path()

    返回:
        dict 或 None
    """
    if path is None:
        path = get_config_path()
        # print("配置文件路径:", path)

    if path.exists():
        try:
            with open(path, "r", encoding="utf-8") as f:
                config = json.load(f)
            return config.get(device_type)
        except Exception as e:
            print(f"加载 {device_type} 配置失败: {e}")
    return None
