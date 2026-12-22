# DF 本地工具清单

[项目入口](../../README.md) · [工具开发规范](AGENTS.md) · [短剧采集](../../drama/workflows/README.md) · [OpenChatCut 分工](openchatcut/README.md)

2026-12-22 按项目负责人确认的第一阶段方案整理。适用 Windows x64。表中路径相对仓库根目录，版本记录本机选型。运行文件、用户配置和媒体放在 Git 忽略的 `workspace/` 中。重新克隆时需另行部署。

## 工具与来源

| 工具与上游 | 版本 | 使用范围 | 本地位置 | 许可或限制 |
| --- | --- | --- | --- | --- |
| [Git for Windows](https://gitforwindows.org/) | 2.54.0.windows.1 | 全项目版本管理 | 沿用系统 Git | GPL-2.0 |
| [Python](https://www.python.org/) | 3.11.15 | DF 脚本 | `workspace/tools/python/311` | PSF |
| [uv](https://github.com/astral-sh/uv) | 0.11.18 | 环境及依赖管理 | `workspace/tools/uv` | MIT 或 Apache-2.0 |
| [FFmpeg 和 FFprobe](https://www.gyan.dev/ffmpeg/builds/) | 8.1.1 full | 探测片长、抽帧 | `workspace/tools/ffmpeg/bin` | 此构建 GPL-3.0-or-later |
| [OpenChatCut](https://github.com/0xsline/OpenChatCut) | 0.2.17 | GP、DR、NW 剪辑 | `workspace/tools/openchatcut` | AGPL-3.0-or-later，素材另计 |
| [OBS Studio](https://obsproject.com/kb/portable-mode) | 32.2.2 | 用户自行录制 | `workspace/tools/obs` | GPL-2.0-or-later，便携副本独立配置 |
| [Krita](https://download.kde.org/stable/krita/5.3.5/) | 5.3.5 x64 ZIP | DR 修图与蒙版复核 | `workspace/tools/krita` | GPL-3.0，桌面配置可能存入用户目录 |
| [ComfyUI](https://github.com/Comfy-Org/ComfyUI/releases/tag/v0.49.0) | 0.49.0 NVIDIA 便携包 | DR 工作流扩展 | `workspace/tools/comfyui` | GPL-3.0，自带 Python 独立使用 |
| [Pillow](https://python-pillow.org/) | 13.0.0 | DR 预览、蒙版 | `workspace/envs/df` | MIT-CMU |
| [rembg](https://github.com/danielgatis/rembg) | 2.0.91 | DR 抠图 | `workspace/envs/df` | MIT |
| [ONNX Runtime](https://onnxruntime.ai/) | 1.32.0 CPU | DR 本地推理 | `workspace/envs/df` | MIT |
| [BiRefNet](https://github.com/ZhengPeng7/BiRefNet) | [general epoch 244](https://github.com/danielgatis/rembg/releases/download/v0.0.0/BiRefNet-general-epoch_244.onnx) | DR 通用前景分割 | `workspace/models/segmentation/birefnet-general.onnx` | MIT，沿用 rembg 校验值 |

完整 Python 依赖见[Windows 版本锁定清单](../../drama/scripts/requirements-win-py311.txt)。安装辅助使用系统 PowerShell、curl、tar。工具版本升级后重新执行检查，避免混用 ComfyUI 的 Python 和 DF 虚拟环境。

## 本机入口

- 双击 `workspace/打开DF终端.cmd`，当前终端优先使用项目内的 Python、FFmpeg、uv。关闭后不影响系统 PATH。
- `workspace/检查环境.cmd` 调用[离线检查脚本](check_df.py)，检查文件、Python 包版本、命令和模型校验值。遇到 FAIL 先核对对应路径和版本。
- `workspace/启动OpenChatCut.cmd` 使用独立用户数据目录。工程和导出路径按作品选择。OBS 由用户自行打开，不自动启动。便携副本不继承原录制参数。
- `workspace/启动Krita.cmd` 用于人工复核。拖入截图或录像到 `workspace/采集人物素材.cmd` 可执行[人物采集](../../drama/workflows/README.md)。
- `workspace/启动ComfyUI.cmd` 只监听回环地址。通过 `workspace/config/models.yaml` 接入 `workspace/models/` 的 image、video、text_encoders、vae、loras、controlnet。后续模型按需添加。输出到 `workspace/drama/output/`。

## 复查与维护

从项目根目录的 DF 终端运行以下命令。若迁移盘符，需用本地 Python 重建虚拟环境并按锁定清单安装。

```bat
python shared\tools\check_df.py
uv pip check --python workspace\envs\df\Scripts\python.exe
python drama\tests\test_collect.py -v
```

## 第一阶段部署记录

- 已部署表中工具和 BiRefNet 通用模型。Krita 和 ComfyUI 便携包按官方 SHA256 核对，BiRefNet 按 rembg 的 MD5 核对。安装包与续传分段留在 `workspace/cache/`，启动时无需读取这些分段。
- OpenChatCut 已试启动并创建项目专属数据目录。OBS 已恢复为独立便携副本，未启动录制。已检查 Python 依赖兼容性、合成视频抽帧及空输入和损坏输入处理。
- 后续按用户要求仅配置环境。未运行 BiRefNet 推理、Krita 和 ComfyUI 启动测试、实际剪辑导出或硬件编解码测试。图像、视频及语音生成模型尚未安装。
