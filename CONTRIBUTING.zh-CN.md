# 贡献指南

[English](CONTRIBUTING.md)

请先在 [catalog.csv](data/catalog.csv) 搜索完整命令名和短名。新命令先核对注册位置、编译开关和工作区。`&if` 与 `if` 是不同入口，`rwz` 则是带预设参数的 `rewrite`。

## 编辑位置

在 [`catalog.csv`](data/catalog.csv) 找到命令对应的 `id`。`batch = 0` 是核心页，其余参考页按数据生成。改变生成页内容时，请修改源数据并重新生成，否则下次构建会覆盖手工修改。

| 类型 | 来源 |
| --- | --- |
| 核心 50 条 | `docs/{zh,en}/commands/<id>.md` |
| 其余 777 条 | `data/reference/*.tsv`, `data/reference/notes-*.txt` |
| 主题与参数 | `data/reference/topics.txt`, `data/reference/options-*.json`, `data/reference/extra-options.txt` |
| `%ufar` 与 `espresso` 参数表 | `data/reference/frontend-options.txt` |
| 参考页、目录与用法修正 | `scripts/reference.py` |
| 参数实际行为 | `data/reference/option-effects.csv`, `scripts/option_effects.py` |
| 示例验收条件 | `data/reference/outcomes.csv`, `scripts/reference_runs.py` |
| 图解与实验表 | `scripts/illustrations.py`, `scripts/comparisons.py`, `scripts/tutorial_pages.py` |
| 学习路线、术语和实验说明 | `docs/{zh,en}/paths.md`, `glossary.md`, `experiments.md` |
| 首页与阅读器 | `scripts/home.js`、`scripts/home.css`、`scripts/view.html`、`scripts/depth.*`、`scripts/tutorial.*` |
| 离线版与多页网站 | `scripts/preview.py`、`scripts/website.py` |
| 浏览器测试 | `scripts/test_site.py`、`scripts/test_website.py` |

`data/reference/` 下命令清单 TSV 的 5 列依次为名称、主题、示例、中英文摘要。`!` 表示未实测的条件示例，`-` 表示该版不提供可执行示例。其他示例必须在 `data/evidence/reference.json` 有记录。短式代码由 `scripts/reference_runs.py` 展开。原理说明每行依次为名称、中文和英文，用波浪号分隔。修改后运行 `python scripts/reference.py`。

### 更新图解

修改 `data/visual-*.tsv` 时，每行用制表符分隔命令 ID、图解类型、英文步骤、中文步骤、英文图注、中文图注。三步之间用 `|` 分隔，无图注时填 `-`。没有合适图解的条目标为 `skip`，留空两列步骤，写明两种语言的理由。

制作三步图解时，在 `data/diagram-art.tsv` 里为每步选用 `scripts/sketches*.py` 或 `scripts/examples_*.py` 中的图元。成对示例放在 `data/diagram-cases.tsv`，并排对照图见 `scripts/lessons.py`，其他成对图形见 `scripts/sketches_cases.py`。`scripts/timelines.py` 中的步骤要与 `abc.rc` 的别名展开顺序一致。运行 `python scripts/test_diagrams.py` 核对示例和脚本顺序。

用 `python scripts/diagrams.py --write` 更新两种语言的 SVG 和手册引用，再检查桌面、窄屏和深色主题下的效果。修改数值前请核对对应示例的输出。

11 个交互实验使用独立的图解与对照表。要更新这部分，先核对实验数据，再按对应生成器运行 `python scripts/illustrations.py` 和 `python scripts/comparisons.py --write`，或 `python scripts/tutorial_pages.py`。修改学习路线后，逐节从新会话重放，确认两种语言的代码、输入路径和结果一致。

当帮助与程序行为冲突时，先跟踪参数从解析到算法调用的过程。用 [option-effects.csv](data/reference/option-effects.csv) 区分未使用的局部设置、跨函数共享状态和不可达分支。对照示例应能区分开启与关闭两种行为。更新 [outcomes.csv](data/reference/outcomes.csv) 时，逐项核对预期输出、统计、求解结论和文件路径。不要直接用新日志覆盖验收条件。

## 手册规范

1. 首句说明作用和适用场景。按“何时用、快速上手、工作原理、参数、易错点、源码与延伸阅读”排列，两种语言的命令、选项、源码链接和结果必须一致。
2. A 级解释算法、代价模型、反例或取舍，配图和对照实验。B 级说明机制、输入表示和结果判读。C 级聚焦常用查询、字段和副作用。层级不代表验证程度。
3. 优先给出能从新会话运行的最小例子。核对帮助、选项串、分支和实际后端。注明初值、翻转开关、位置参数、文件副作用及工作区。
4. 结果区分 SAT、UNSAT、未决、无操作和崩溃。记录输入、版本、输出与附加检查。外部依赖、未测参数和推断应注明。
5. 新增内容应有分发权限。移除本机路径、私有设计和联系方式，保留来源及必要声明。

## 检查

```sh
python -m pip install -r requirements.txt
python scripts/reference.py --check
python scripts/validate.py
python scripts/preview.py site/index.html
python scripts/release.py dist/ABC-Handbook.zip
```

首次运行浏览器检查时，先执行以下两条安装命令。如果本机已装好 Playwright 与 Chromium，直接运行第三条即可。示例重放前先阅读 [复现说明](reports/reproduction.zh-CN.md)，仅对可信代码进行本地实跑。CI 不会执行投稿中的 ABC 命令。

```sh
python -m pip install playwright
python -m playwright install chromium
python scripts/test_site.py site/index.html
```

## 网站预览与发布

在仓库根目录构建网站，输出目录需为空或尚未创建。预览时打开 `build/web/index.html`。浏览器测试会启动仅监听本机的临时服务器，检查子目录部署、独立命令链接、搜索和离线下载。

```sh
python scripts/website.py build/web
python scripts/test_website.py build/web
```

部署仅对公开仓库生效。首次上线时，将 GitHub Pages 的来源设为 GitHub Actions，将仓库变量 `HANDBOOK_PAGES` 设为 `enabled`，再在 `main` 手动运行 **Publish handbook**。后续推送到 `main` 时，工作流会在检查通过后部署同一份网站。上线后，用部署返回的地址更新 README 和仓库主页。移除变量可停止后续部署，已上线的网站需在 Pages 设置中另行下线。
