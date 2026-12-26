# -*- coding: utf-8 -*-
"""一键安装 FrostedGlass 桌面配置到本机 Rainmeter。用法: python install.py [--restart] [--skins-dir 路径]"""
import argparse
import os
import shutil
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
LAYOUT_NAME = 'FrostedGlass-天蓝布局'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--restart', action='store_true', help='安装后重启 Rainmeter 并加载布局')
    ap.add_argument('--skins-dir', default='', help='自定义 Skins 目录（默认 %%USERPROFILE%%\\Documents\\Rainmeter\\Skins）')
    args = ap.parse_args()

    skins_dir = args.skins_dir or os.path.join(os.path.expanduser('~'), 'Documents', 'Rainmeter', 'Skins')
    appdata_rm = os.path.join(os.environ.get('APPDATA', ''), 'Rainmeter')
    if not appdata_rm:
        sys.exit('未找到 APPDATA 环境变量，请用 Windows 运行。')
    os.makedirs(skins_dir, exist_ok=True)

    # 检查 AudioLevel 插件
    local_plugins = os.path.join(appdata_rm, 'Plugins', 'AudioLevel.dll')
    inst_plugins = r'D:\Rainmeter\Plugins\AudioLevel.dll'
    if not os.path.isfile(local_plugins) and not os.path.isfile(inst_plugins):
        print('[提示] 未在默认插件目录找到 AudioLevel.dll。音频可视化需要 64 位 AudioLevel 插件，请先安装。')

    # 复制皮肤
    dst_skin = os.path.join(skins_dir, 'FrostedGlass')
    print('复制皮肤 ->', dst_skin)
    shutil.copytree(os.path.join(HERE, 'Skins', 'FrostedGlass'), dst_skin, dirs_exist_ok=True)

    # 复制全局设置到 AppData（FrostedGlass 运行时读取位置）以及 @Resources
    settings_src = os.path.join(HERE, 'Settings', 'FrostedGlass-Settings.inc')
    if os.path.isfile(settings_src):
        shutil.copy2(settings_src, os.path.join(appdata_rm, 'FrostedGlass-Settings.inc'))

    # 复制原生布局（Rainmeter 重启后才会扫描 Layouts 目录）
    layout_src = os.path.join(HERE, 'Layout', LAYOUT_NAME)
    layout_dst = os.path.join(appdata_rm, 'Layouts', LAYOUT_NAME)
    print('复制布局 ->', layout_dst)
    os.makedirs(layout_dst, exist_ok=True)
    for fn in os.listdir(layout_src):
        shutil.copy2(os.path.join(layout_src, fn), os.path.join(layout_dst, fn))

    if not args.restart:
        print('安装完成！请重启 Rainmeter，然后右键托盘雨滴图标 -> 布局 -> ' + LAYOUT_NAME)
        return

    # 找到 Rainmeter.exe（默认 D:\Rainmeter 或注册表/常见安装路径）
    candidates = [
        r'D:\Rainmeter\Rainmeter.exe',
        r'C:\Program Files\Rainmeter\Rainmeter.exe',
        r'C:\Program Files (x86)\Rainmeter\Rainmeter.exe',
    ]
    exe = next((p for p in candidates if os.path.isfile(p)), None)
    if not exe:
        print('未自动找到 Rainmeter.exe，请手动重启 Rainmeter 并加载布局 ' + LAYOUT_NAME)
        return

    subprocess.run(['taskkill', '/F', '/IM', 'Rainmeter.exe'], capture_output=True)
    time.sleep(1)
    subprocess.Popen([exe])
    time.sleep(6)
    subprocess.run([exe, '!LoadLayout', LAYOUT_NAME], capture_output=True)
    print('已重启 Rainmeter 并尝试加载布局：' + LAYOUT_NAME)


if __name__ == '__main__':
    main()
