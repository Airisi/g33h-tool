import glob
import os
import shutil
import sys
import importlib.util
import time
import zipfile

from PyInstaller.__main__ import run

# 项目根目录
dir_path = os.path.abspath(os.path.dirname(__file__))

# 动态获取版本号（确保 g33h_tool.py 中定义 APP_VERSION）
g33h_path = os.path.join(dir_path, 'main.py')
spec = importlib.util.spec_from_file_location('app', g33h_path)
app_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(app_module)
APP_VERSION = getattr(app_module, 'APP_VERSION', '0.0.0')

# 输出可执行名称，包含版本号
exe_name = f"g33h_tool_{APP_VERSION}"

# 清理旧的打包产物
for folder in ('build', 'dist'):
    path = os.path.join(dir_path, folder)
    if os.path.exists(path):
        print(f"Removing directory: {path}")
        shutil.rmtree(path)

for sf in glob.glob(os.path.join(dir_path, 'g33h_tool_*.spec')):
    print(f"Removing file: {sf}")
    os.remove(sf)

# 构建 PyInstaller 参数列表
opts = [
    f'--name={exe_name}',       # 可执行文件/目录名称，带版本
    '--windowed',                # 不显示控制台
    '--onedir',                  # 目录模式，便于热更新
]

# 自动包含所有资源目录，支持背景图及其他静态文件
resource_dirs = ['configs', 'core', 'ui', 'image', 'utils', 'docs']
for rd in resource_dirs:
    src = os.path.join(dir_path, rd)
    if os.path.isdir(src):
        opts.append(f"--add-data={src}{os.pathsep}{rd}")
    else:
        print(f"Warning: Resource directory not found: {src}")

# # 包含根目录下的 .ini 文件
# for fname in os.listdir(dir_path):
#     if fname.lower().endswith('.ini'):
#         ini_path = os.path.join(dir_path, fname)
#         opts.append(f"--add-data={ini_path}{os.pathsep}.")
#         print(f"Including ini file: {fname}")

# 如果存在应用图标，则添加 --icon 参数
icon_file = os.path.join(dir_path, 'image', 'logo.ico')
if os.path.isfile(icon_file):
    opts.append(f'--icon={icon_file}')
else:
    print(f"Warning: Icon file not found at {icon_file}, skipping icon.")

# 通用选项
opts += [
    '--clean',                   # 清理临时文件
    '--noconfirm',               # 不提示交互
    '--log-level=INFO',          # 日志级别
    g33h_path                    # 入口脚本
]

if __name__ == '__main__':
    print(f"Starting build for {exe_name} with PyInstaller...")
    try:
        run(opts)
        print("Build completed successfully.")
    except Exception as e:
        print(f"Build failed: {e}")
        sys.exit(1)

    time.sleep(2)

    # === 重命名构建输出目录 ===
    original_dist_dir = os.path.join(dir_path, "dist", exe_name)
    target_dist_dir = os.path.join(dir_path, "dist", "g33h_tool")
    if os.path.exists(original_dist_dir):
        try:
            if os.path.exists(target_dist_dir):
                shutil.rmtree(target_dist_dir)
            os.rename(original_dist_dir, target_dist_dir)
            print(f"重命名输出目录为: {target_dist_dir}")
        except Exception as e:
            print(f"重命名失败: {e}")
    else:
        print(f"未找到输出目录: {original_dist_dir}")

    # === 打包为 zip 文件 ===
    base_dir_name = os.path.basename(target_dist_dir)
    zip_path = os.path.join(dir_path, "dist", f"{exe_name}.zip")
    try:
        with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for root, _, files in os.walk(target_dist_dir):
                for file in files:
                    file_path = os.path.join(root, file)
                    arcname = os.path.join(base_dir_name, os.path.relpath(file_path, start=target_dist_dir))
                    zipf.write(file_path, arcname)
        print(f"已打包为压缩文件: {zip_path}")
    except Exception as e:
        print(f"打包失败: {e}")
