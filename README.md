# Rainmeter FrostedGlass + 音频可视化桌面配置

一套基于 [FrostedGlass](https://github.com/itsasifme/rainmeter-frosted-glass-widgets) 改造的 Windows 桌面美化配置（Rainmeter 5.x，150% DPI 调校），主打 **纯透明音频可视化** 与 **天蓝边框毛玻璃卡片** 搭配。

## 效果预览

| 圆环音频（差速残缺弧 + 中心圆徽） | 底部跳动柱状（深蓝地平线 + 镜像渐淡倒影） |
| :---: | :---: |
| ![AudioRing](screenshots/ring.png) | ![AudioBars](screenshots/bars.png) |

## 组件一览

| 组件 | 路径 / 来源 | 说明 |
| --- | --- | --- |
| 圆环音频 `AudioRing` | `Skins/FrostedGlass/AudioRing` | 96 根天蓝径向柱（AudioLevel 驱动）；内部两段残缺圆环差速反向变速旋转；中心嵌入圆形抠图的圆徽 `logo.png`；**左键单击打开 `D:\AAAAAAHOME\Music`** |
| 柱状音频 `AudioBars` | `Skins/FrostedGlass/AudioBars` | 64 根跳动柱（频谱平滑算法参考 Monstercat Visualizer）；下方配深蓝实线地平线（两端各伸出 6px）与双段透明度渐淡镜像倒影；**左键单击打开 `D:\AAAAAAHOME\Music`** |
| 毛玻璃卡片组 | `Skins/FrostedGlass/Cards` | FrostedGlass 原卡片开启 CPU/GPU 实时曲线（`GraphCPU` / `GraphGPU`）；边框改为 4px 天蓝（`80,200,255`）；窗口圆角裁剪去外发光、去内部渐变柔光；天气城市设为青岛 |
| 时钟 | `Skins/FrostedGlass/Clock` | 原 FrostedGlass 时钟，固定为浅色背景「黑色版」：字色 `28,30,36`（`ClockColor`）+ 原版淡白柔光投影，字重保持原版常规粗细 |

所有组件都是**原生 Rainmeter 配置 + AudioLevel 音频插件**，无播放器、无封面依赖、无额外 exe/dll，可直接拖放位置。

## 环境要求

1. **Rainmeter 5.0+（64 位）**，安装目录默认或自定义均可。
2. **AudioLevel 音频插件**（64 位 `AudioLevel.dll`，一般放在 `%APPDATA%\Rainmeter\Plugins` 或 Rainmeter 安装目录的 `Plugins` 下；若已有 Pulso / Monstercat Visualizer 等带 AudioLevel 的主题则已具备）。

## 安装与恢复布局

### 方法一：一键安装脚本（推荐）

在本仓库目录运行（默认按标准路径 `%USERPROFILE%\Documents\Rainmeter\Skins` 与 `%APPDATA%\Rainmeter` 查找）：

```bash
python install.py --restart
```

脚本会把 `Skins/FrostedGlass` 复制到本地皮肤目录、把布局放进 Rainmeter 的 `Layouts` 目录，并自动重启 Rainmeter 加载 `FrostedGlass-天蓝布局`。也可以加 `--skins-dir` 指定自定义皮肤目录。

### 方法二：手动安装

1. 把 `Skins/FrostedGlass` 整个文件夹复制到 `文档\Rainmeter\Skins\` 下。
2. 把 `Layout/FrostedGlass-天蓝布局` 整个文件夹复制到 `%APPDATA%\Rainmeter\Layouts\` 下。
3. 重启 Rainmeter，右键任务栏雨滴图标 → **布局（Layouts）→ FrostedGlass-天蓝布局** 即可一键恢复全部位置与开启状态。
4. （可选）用 `Settings/FrostedGlass-Settings.inc` 覆盖 `Skins/FrostedGlass/@Resources/Settings.inc` 以应用青岛天气等全局设置；仓库根目录的 `Rainmeter.ini` 是完整配置快照，供备份对照使用。

## 自定义速查

### AudioRing（`AudioRing.ini` 顶部 `[Variables]`）

| 变量 | 当前值 | 作用 |
| --- | --- | --- |
| `ArcSpan1` / `ArcSpan2` | `288` / `80` | 外弧 / 内弧跨度（度），外弧为 4/5 圆周 |
| `ArcR1` / `ArcW1` | `100` / `7` | 外弧半径与线宽 |
| `ArcR2` / `ArcW2` | `87` / `5` | 内弧半径与线宽 |
| `ArcStep1` / `ArcStep2` | `0.0055` / `-0.0125` | 平均转速步长（正数顺时针，负数逆时针） |
| `ArcVar1` / `ArcVar2` | `0.85` | 变速幅度（速度在基准 15%~185% 间正弦波动） |
| `ArcModStep1` / `ArcModStep2` | `0.028` / `0.042` | 加减速循环速度（两弧周期不同，快慢交错） |
| `[MeterLogo]` `W`/`H` | `166` | 中心圆徽直径，换图片直接替换同目录 `logo.png` |

### AudioBars（`AudioBars.ini`）

| 位置 | 参数 | 作用 |
| --- | --- | --- |
| `[Variables]` | `BarColor=80,200,255,255` | 柱子颜色 |
| `[Variables]` | `Multiplier=40` / `Sensitivity=35` | 跳动灵敏度 |
| `[HorizonSolid]` | `Fill Color 20,110,170,255`、宽 `372` | 深蓝地平线颜色与长度 |
| `MirrorFade1_*` / `MirrorFade2_*` | `alpha=85` / `26` | 倒影近段与远段的透明度 |

### 点击打开音乐文件夹

`AudioRing.ini` 和 `AudioBars.ini` 的 `[Rainmeter]` 段都有：

```ini
LeftMouseUpAction=["explorer.exe" "D:\AAAAAAHOME\Music"]
```

单击组件即可在资源管理器中打开该目录，改成自己的路径后刷新皮肤生效。

## 目录结构

```text
├── Skins/FrostedGlass/                # 完整皮肤（含改造后的卡片、圆环、柱状）
├── Layout/FrostedGlass-天蓝布局/       # Rainmeter 原生布局文件 + logo 副本
├── Settings/                          # FrostedGlass 全局设置备份（青岛天气等）
├── Rainmeter.ini                      # 当前完整 Rainmeter 配置快照
├── screenshots/                       # 预览图
└── install.py                         # 一键安装脚本
```

## 来源与许可证致谢

- **FrostedGlass** — 原作者 [itsasifme](https://github.com/itsasifme/rainmeter-frosted-glass-widgets)，MIT License。卡片框架、时钟与毛玻璃机制基于该项目修改，本仓库中的相关改造同样以 MIT 发布。
- **柱状频谱平滑算法** — 参考 [Monstercat Visualizer](https://github.com/marcopixel/monstercat-visualizer)（marcopixel，MIT License）。
- **圆环放射柱状结构** — 参考 VisBubble 3.0（作者 Malody Hoe / undefinist，原包标注 CC BY-NC-SA 3.0，仅限非商业个人美化用途）。
- **中心圆徽 `logo.png`** — 源自游戏《鸣潮》黑海岸泰缇斯（TETHYS SYSTEM）标识图片的圆形抠图，原图案版权归库洛游戏所有，仅作个人桌面美化展示，不主张任何权利。
