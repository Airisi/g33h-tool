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

# 动态获取版本号（确保 main.py 中定义 APP_VERSION）
g33h_path = os.path.join(dir_path, "main.py")
spec = importlib.util.spec_from_file_location("app", g33h_path)
app_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(app_module)
APP_VERSION = getattr(app_module, "APP_VERSION", "0.0.0")

# 输出可执行名称，包含版本号
exe_name = f"g33h_tool_{APP_VERSION}_linux_arm64"

# 清理旧产物
for folder in ("build", "dist"):
    path = os.path.join(dir_path, folder)
    if os.path.exists(path):
        print(f"Removing directory: {path}")
        shutil.rmtree(path)

for sf in glob.glob(os.path.join(dir_path, "*.spec")):
    print(f"Removing file: {sf}")
    os.remove(sf)

# PyInstaller 参数
opts = [
    f"--name={exe_name}",
    "--onedir",
    "--noconsole",          # 无桌面环境：不要 windowed
]

# 自动包含资源目录
resource_dirs = ['configs', 'core', 'ui', 'image', 'utils', 'docs']
for rd in resource_dirs:
    src = os.path.join(dir_path, rd)
    if os.path.isdir(src):
        opts.append(f"--add-data={src}{os.pathsep}{rd}")
    else:
        print(f"Warning: Resource directory not found: {src}")

# 通用选项
opts += [
    "--clean",
    "--noconfirm",
    "--log-level=INFO",
    g33h_path,
]

if __name__ == "__main__":
    print(f"Starting build for {exe_name} (linux/arm64)...")

    try:
        run(opts)
        print("Build completed successfully.")
    except Exception as e:
        print(f"Build failed: {e}")
        sys.exit(1)

    time.sleep(1)

    # === 重命名输出目录 ===
    original_dist_dir = os.path.join(dir_path, "dist", exe_name)
    target_dist_dir = os.path.join(dir_path, "dist", "g33h_tool")

    if os.path.exists(original_dist_dir):
        if os.path.exists(target_dist_dir):
            shutil.rmtree(target_dist_dir)
        os.rename(original_dist_dir, target_dist_dir)
        print(f"重命名输出目录为: {target_dist_dir}")
    else:
        print(f"未找到输出目录: {original_dist_dir}")
        sys.exit(2)

    # === 打包 zip ===
    base_dir_name = os.path.basename(target_dist_dir)
    zip_path = os.path.join(dir_path, "dist", f"{exe_name}.zip")

    try:
        with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zipf:
            for root, _, files in os.walk(target_dist_dir):
                for file in files:
                    file_path = os.path.join(root, file)
                    arcname = os.path.join(
                        base_dir_name,
                        os.path.relpath(file_path, start=target_dist_dir),
                    )
                    zipf.write(file_path, arcname)
        print(f"已打包为压缩文件: {zip_path}")
    except Exception as e:
        print(f"打包失败: {e}")
        sys.exit(3)
