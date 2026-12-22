# 短剧工作流

[短剧入口](../README.md) · [工具清单](../../shared/tools/README.md) · [人物采集规范](../docs/人物素材采集规范.md)

## 默认外观采集

从本地 `workspace/打开DF终端.cmd` 运行[采集脚本](../scripts/collect.py)。先按采集规范确定人物编号并复制档案及报告模板。下方编号仅作示例。

```bat
python drama\scripts\collect.py "素材\旋转录屏.mp4" OP-0001_示例 --count 8 --frames-only
python drama\scripts\collect.py "素材\正面截图.png" OP-0001_示例
```

1. 将示例路径换成实际路径。录像默认等距抽取 8 帧，支持 1 至 32 帧。单张图片直接处理。建议先用 `--frames-only` 看角度，避免批量推理耗时。
2. 去掉 `--frames-only` 后使用 BiRefNet 在 CPU 上逐张抠图。双击或拖放到 `workspace/采集人物素材.cmd` 也会执行抠图。
3. 输出位于 `workspace/drama/assets/reference/characters/<编号_名称>/`。在 `preview/<批次>/` 查看 sheet.jpg 和 manifest.json。按同一批次在 `appearance/SK-0001_默认外观/` 查找 fullbody 抽帧、cutouts 透明图、masks 蒙版。录屏时间为请求定位的秒数。程序不判断镜头内容或视角。
4. 原片保留在原路径，清单只记录源文件名。生产库仅创建同编号的空目录。人工核对视角、遮挡及装备边缘后填写档案、缺失项与补录记录。原设和制作设计分别保存。

出现错误时先检查输入和工具清单。失败批次可能保留部分帧，未生成 manifest.json 的批次视为未完成。重试会使用新的批次号。未下载模型时仍可只抽帧。

## 验证

在 DF 终端运行 `python drama\tests\test_collect.py -v`，使用临时合成样片检查中文路径、重复采集、空输入、损坏输入与非法编号。设置 `set DF_TEST_MODEL=1` 后再运行，增加实际 ONNX 推理及透明通道与蒙版一致性检查。真实人物的抠图质量仍需人工评估。
