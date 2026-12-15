# 贡献指南 · Contributing

请先在 [catalog.csv](data/catalog.csv) 搜索完整命令名和短名。新命令先核对注册位置、编译开关和工作区。`&if` 与 `if` 是不同入口，`rwz` 则是带预设参数的 `rewrite`。

Start with [catalog.csv](data/catalog.csv). Check the registration, build guards and workspace. Keep prefixes intact. A shortcut or preset links to its canonical command.

## 编辑位置 · Where to edit

在 [`catalog.csv`](data/catalog.csv) 找到命令对应的 `id`。`batch = 0` 是核心页，其余参考页按数据生成。改变生成页内容时，请修改源数据并重新生成，否则下次构建会覆盖手工修改。

Use the `id` in [`catalog.csv`](data/catalog.csv) for filenames. Core entries have `batch = 0`. All other guides are generated. Edit their data sources and regenerate, since a later build can overwrite changes made directly to generated pages.

| 类型 · Type | 来源 · Source |
| --- | --- |
| 核心 50 条 · Core guides | `docs/{zh,en}/commands/<id>.md` |
| 其余 777 条 · Reference guides | `data/reference/*.tsv`, `data/reference/notes-*.txt` |
| 主题与参数 · Topics and options | `data/reference/topics.txt`, `data/reference/options-*.json`, `data/reference/extra-options.txt` |
| `%ufar` 与 `espresso` 参数表 · Specialized parsers | `data/reference/frontend-options.txt` |
| 参考页、目录与用法修正 · Guides, indexes and corrected synopses | `scripts/reference.py` |
| 参数实际行为 · Option behavior | `data/reference/option-effects.csv`, `scripts/option_effects.py` |
| 示例验收条件 · Expected results | `data/reference/outcomes.csv`, `scripts/reference_runs.py` |
| 图解与实验表 · Illustrations and comparisons | `scripts/illustrations.py`, `scripts/comparisons.py`, `scripts/tutorial_pages.py` |
| 学习路线、术语和实验说明 · Paths, glossary and experiment notes | `docs/{zh,en}/paths.md`, `glossary.md`, `experiments.md` |
| 离线站点 · Reader | `scripts/preview.py`, `scripts/view.html`, `scripts/depth.*`, `scripts/tutorial.*` |

`*.tsv` 的 5 列依次为名称、主题、示例、中英文摘要。`!` 表示未实测的条件示例，`-` 表示该版不提供可执行示例。其他示例必须在 `data/evidence/reference.json` 有记录。短式代码由 `scripts/reference_runs.py` 展开。原理说明每行依次为名称、中文和英文，用波浪号分隔。修改后运行 `python scripts/reference.py`。

Each TSV row stores name, topic, recipe, Chinese lead and English lead. Prefix a conditional recipe with `!` or use `-` for a restricted entry. Other recipes need a matching record. The notes files use tilde-separated name, Chinese and English fields. Regenerate reference pages with `python scripts/reference.py`.

图解页的对照实验表也由脚本生成。要更新这部分，先核对实验数据，再按对应生成器运行 `python scripts/illustrations.py` 和 `python scripts/comparisons.py --write`，或 `python scripts/tutorial_pages.py`。修改学习路线后，逐节从新会话重放，确认两种语言的代码、输入路径和结果一致。

Illustrated pages contain generated comparison sections. After reviewing the evidence, refresh the relevant set with `python scripts/illustrations.py` and `python scripts/comparisons.py --write`, or with `python scripts/tutorial_pages.py`. For learning paths, replay each section in a fresh session and compare the code, input paths and results between languages.

当帮助与程序行为冲突时，先跟踪参数从解析到算法调用的过程。用 [option-effects.csv](data/reference/option-effects.csv) 区分未使用的局部设置、跨函数共享状态和不可达分支。对照示例应能区分开启与关闭两种行为。更新 [outcomes.csv](data/reference/outcomes.csv) 时，逐项核对预期输出、统计、求解结论和文件路径。不要直接用新日志覆盖验收条件。

Trace a flag to the operation that consumes it. Record unused settings, shared state and unreachable branches separately. Use a control case that can distinguish the two behaviors. Review the expected output, statistics, verdicts and file paths independently before accepting a new capture.

## 手册规范 · Editorial standard

1. 首句说明作用和适用场景。按“何时用、快速上手、工作原理、参数、易错点、源码与延伸阅读”排列，两种语言的命令、选项、源码链接和结果必须一致。  
   Begin with the decision a reader needs to make. Use When to use, Quick start, How it works, Options, Pitfalls and Source and further reading. Match code, flags, links and results across languages.
2. A 级解释算法、代价模型、反例或取舍，配图和对照实验。B 级说明机制、输入表示和结果判读。C 级聚焦常用查询、字段和副作用。层级不代表验证程度。  
   Grade A adds illustrated comparisons and trade-offs. B explains mechanism, inputs and interpretation. C focuses on lookup, fields and side effects. Evidence status is independent.
3. 优先给出能从新会话运行的最小例子。核对帮助、选项串、分支和实际后端。注明初值、翻转开关、位置参数、文件副作用及工作区。  
   Prefer minimal, fresh-session examples. Cross-check help, parser, branches and backend. Identify defaults, toggles, positional arguments, side effects and workspace.
4. 结果区分 SAT、UNSAT、未决、无操作和崩溃。记录输入、版本、输出与附加检查。外部依赖、未测参数和推断应注明。  
   Separate SAT, UNSAT, undecided, no-op and crash outcomes. Record inputs, version, outputs and checks. Mark external dependencies, untested flags and inferences.
5. 新增内容应有分发权限。移除本机路径、私有设计和联系方式，保留来源及必要声明。  
   Only submit redistributable material. Remove private designs, machine paths and contact data. Preserve provenance and required notices.

## 检查 · Checks

```sh
python -m pip install -r requirements.txt
python scripts/reference.py --check
python scripts/validate.py
python scripts/preview.py site/index.html
python scripts/release.py dist/ABC-Handbook.zip
```

首次运行浏览器检查时，先执行以下两条安装命令。如果本机已装好 Playwright 与 Chromium，直接运行第三条即可。示例重放前先阅读 [复现说明](reports/reproduction.md)，仅对可信代码进行本地实跑。CI 不会执行投稿中的 ABC 命令。

The first two commands below install Playwright and Chromium for browser checks. If both are already installed, run just the third. Follow the [reproduction guide](reports/reproduction.md) before replaying trusted examples locally. CI does not execute submitted ABC commands.

```sh
python -m pip install playwright
python -m playwright install chromium
python scripts/test_site.py site/index.html
```
