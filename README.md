# DF

## 项目简介

DF 是个人游戏自媒体项目，涵盖游戏实战记录、短剧创作、平台运营与自动化开发。

## 项目目标

让每件作品从选题、脚本到发布和复盘都有可追溯的记录，积累可复用的模板和工具。

## 当前阶段

仓库初始化。仅建立目录、索引与协作规范，尚未开发工具或引入运行依赖。

## 核心约束

- 过去、当前和未来的全部项目会话及成果均排除在公司周报、月报、绩效考核和工作量统计之外。
- 使用简体中文和 UTF-8。敏感信息、私人数据、生产素材与模型留在本地。
- 变更前阅读[协作规范](AGENTS.md)。仅做本地版本管理，未经授权不推送。

## 目录导航

- [知识库](docs/README.md)
- [作品库](content/README.md)
- [模板](templates/README.md)
- [提示词](prompts/README.md)
- [自动化工具](tools/README.md)
- [配置](config/README.md)
- [数据](data/README.md)
- [视觉资源](assets/README.md)
- [测试](tests/) — 工具的回归测试与小型脱敏样例

本地目录不随 Git 分发。首次检出后按需创建 `data/private/` 和 `workspace/`，后者分为录像 recordings、片段 clips、音频 audio、生成物 generated、工程 projects、成片 exports、模型 models、缓存 cache 和日志 logs。

## 文档索引

从本页选择模块，在模块 README 中定位专题，再按需打开具体文档。例如从[知识库](docs/README.md)进入[视频制作](docs/04-视频制作/)查找制作流程。专题随实际需求建立。

## 内容分类

| 前缀 | 作品目录 | 内容 |
| --- | --- | --- |
| GP | [gameplay](content/gameplay/) | 游戏实战、竞技成长记录 |
| DR | [dramas](content/dramas/) | 游戏短剧、搞笑剧情、故事视频 |
| NW | [news](content/news/) | 游戏资讯 |
| EV | [events](content/events/) | 活动讲解 |
| WP | [weapons](content/weapons/) | 改枪码、武器分享 |

各类独立从 0001 递增，一件作品一个目录。例如 `content/dramas/DR-0001/` 对应本地 `workspace/clips/DR-0001/`。详见[编号规范](content/AGENTS.md)。

## 当前任务

核对目录、索引、忽略规则和首次提交范围。本阶段不制作具体作品。

## 待讨论事项

优先覆盖哪款游戏？首发平台和首期栏目如何选择？上述事项尚未确定。

## 变更记录

查看[项目变更记录](CHANGELOG.md)。
