
# 板卡校准工具（SSH）

## 1. 项目简介

本项目是一个基于 **PyQt + SSH** 的板卡校准工具，用于：

- 通过 SSH 连接嵌入式设备
- 远程执行板卡校准命令
- 可视化显示校准过程与结果
- 支持不同设备 / 不同校准流程配置

适用于：
- 研发调试
- 产线校准
- 现场维护

---

## 2. 功能特性

- ✅ SSH 设备连接（Paramiko）
- ✅ 图形化操作界面（PyQt + Qt Designer）
- ✅ 校准流程配置化（YAML）
- ✅ 实时日志显示
- ✅ 校准结果保存
- ✅ 易扩展的工程结构

---

## 3. 项目结构

```text
calibration_tool/
├── main.py                     # 程序入口
├── requirements.txt            # 依赖列表
├── README.md                   # 项目说明
│
├── ui/                         # UI 相关文件
│   ├── designer/               # Qt Designer .ui 文件
│   ├── generated/              # pyuic 生成的 .py（勿手改）
│   └── main_window.py          # UI 逻辑
│
├── core/                       # 核心业务
│   ├── calibration/            # 校准业务域
│   │   ├── calibrator.py       # 校准流程（核心业务）
│   │   ├── profiles.py         # 校准模板/配置
│   │   └── validator.py        # 校准结果校验
│   │
│   ├── devices/                # 被测设备抽象（DUT）
│   │   ├── dut.py              # DUT 统一接口
│   │   └── cmx_client.py           # libcmx 相关封装
│   │
│   └── transports/             # 传输/连接层
│       ├── ssh_client.py 
│       └── onlly_tcp_client.py
|
├── utils/                      # 工具类
│   └── log_manager.py          # 日志管理
│
├── configs/                    # 配置文件
|  └── device_config.json       # 自动保存的设备配置
│
└── docs/                       # 项目文档

````

---

## 4. 运行环境

* Python >= 3.8
* 操作系统：

    * Windows 10 / 11
    * Ubuntu 20.04+
* 网络可访问目标设备（SSH）

---

## 5. 安装依赖

建议使用虚拟环境：

```bash
python -m venv venv
venv\Scripts\activate           # Windows
```

更新依赖列表：

```bash
pip freeze > requirements.txt
```

安装依赖：

```bash
pip install -r requirements.txt
```

---

## 6. UI 文件转换（Qt Designer）

修改 `.ui` 文件后，需要重新生成 Python 文件：

```bash
pyside6-uic ui/designer/main_window.ui -o ui/generated/ui_main_window.py
```

> ⚠️ 注意：
>
> * `ui/generated/` 下的文件 **不要手动修改**
> * 所有逻辑写在 `ui/main_window.py`

---

## 7. 配置说明

### 7.1 示例配置文件

`configs/example.yaml`：

```yaml
device:
  host: 192.168.1.100
  port: 22
  username: root
  password: root

calibration:
  steps:
    - cd /opt/calibration
    - ./init_board.sh
    - ./calibrate_adc.sh
    - ./calibrate_dac.sh
    - ./save_result.sh
```

### 7.2 本地配置

复制示例配置：

```bash
cp configs/example.yaml configs/local.yaml
```

修改为实际设备参数。

⚠️ `local.yaml` 不会被提交到 Git。

---

## 8. 运行程序

```bash
python main.py
```

---

## 9. Git 使用规范（简要）

* `main`：稳定可发布版本
* `dev`：日常开发
* `feature/*`：新功能
* `fix/*`：问题修复

提交信息示例：

```text
feat: add adc calibration process
fix: handle ssh connection timeout
```

---

## 10. 打包发布（可选）

```bash
pyinstaller -F -w main.py
```

生成文件位于 `dist/` 目录。

---

## 11. 注意事项

* 请勿将设备密码提交到仓库
* 校准命令修改请单独提交 commit
* UI 卡顿问题请确认校准流程运行在线程中

---

## 12. 联系 / 维护说明

维护人：XXX
用途：内部工具 / 产线工具
