# 短剧外部工具记录

[工作流](workflows/README.md) · [共用工具](../shared/README.md)

| 环节 | 候选工具 | 样本验证目标 |
| --- | --- | --- |
| 录制与抽帧 | OBS、FFmpeg | 旋转录像可提取清晰的不同角度 |
| 自动抠图 | rembg、BiRefNet | 保留装备边缘和细小附件 |
| 外观描述 | Qwen3-VL | 对不可见细节标记未知 |

版本、来源、许可和部署记录见[工具清单](../shared/tools/README.md)。[采集脚本](workflows/README.md)支持抽帧与抠图。Qwen3-VL 仅为候选，真实人物样本待验证。
