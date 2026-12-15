# 覆盖与局限 · Coverage and limitations

**827 个条目均有中英文页面。** [命令目录](../data/catalog.csv)的 `verification` 列区分实测、条件示例和受限命令。[页面清单](../data/index.csv)的 `status` 列记录双语文件是否齐全。[旧稿缺口](../data/old-gaps.csv)包括当年未覆盖的 288 个条目，[当前缺页表](../data/missing.csv)仅剩表头。可查阅[归并依据](inventory.zh.md)和[分组统计](../data/coverage.csv)。

The [catalog](../data/catalog.csv) records example verification separately from bilingual file coverage in [index.csv](../data/index.csv). All 288 [historical gaps](../data/old-gaps.csv) now have pages. The [current missing list](../data/missing.csv) has only a header. See the [migration notes](inventory.zh.md) and [counts by group](../data/coverage.csv).

## 名称与范围 · Names and scope

| 覆盖项 · Measure | 数量 · Count |
| --- | ---: |
| 旧稿 / 匹配的独立条目 · Legacy files / matched entries | 591 / 539 |
| 旧稿未覆盖条目 / 现存缺页 · Former gaps / missing today | 288 / 0 |
| 有重复旧稿的条目 / 多余旧稿 · Duplicate groups / extra files | 42 / 43 |
| 未匹配旧稿 · Unresolved old files | 9 |
| 编译注册名 / 规范内置命令 · Built-in names / canonical entries | 814 / 799 |
| 配置别名及脚本 / 规范独立脚本 · RC definitions / canonical scripts | 112 / 28 |
| 含未解析依赖的配置条目 · Unresolved RC definitions | 8 |
| A 深读 / B 标准 / C 速查 · In depth / standard / quick | 11 / 732 / 84 |
| 实测 / 条件示例 / 本版受限 · Tested / conditional / limited | 594 / 215 / 18 |

名称以固定版 Windows 构建的实际注册与配置为边界。普通网络、GIA、字级、SN 和 PLA 中的同名操作分别保留。内置别名合并依据注册位置和处理函数，预设参数保留在目标页。独立脚本逐项记录展开式。原稿可通过 [迁移表](../data/migration.csv) 的路径和 Git blob 标识追溯。

The scope follows the pinned Windows build and its configuration. The prefixes `&`, `%`, `@` and `|` distinguish workspaces. Built-in aliases share a page based on registration and handler identity. Presets retain their arguments and independent scripts retain their expansions. The [migration map](../data/migration.csv) records legacy paths and blob identifiers.

[前一份静态清单](../data/reference/previous.csv) 来自 ABC `35c3375757115622d5e1d83e3a998e37a4432241`，共有 849 个原始名称。本次实际注册与配置合并后共 917 个原始名称，含 9 个同时存在于两份表中的同名入口。本次独有 71 个，旧表独有 `%yosys`、`mfs3`、`&mfsd`。静态提取、平台和编译条件不同，名称差集不能直接解释为版本增删。

The earlier static inventory has 849 names. The current inventory has 917 before canonicalization, with nine overlaps between runtime names and RC definitions. The 71 current-only and three earlier-only spellings reflect different collection methods and builds as well as possible source changes.

## 示例输入 · Example inputs

[固定版配置](../abc.rc)和 19 个示例文件（含 [pilot.blif](../examples/pilot.blif)）随手册和离线阅读器里的 `examples.zip` 一起提供。169 组实验中，138 组只需配套输入，另 31 组使用上游 [i10.aig](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/i10.aig)。请将该原始文件放在 `abc.rc` 同一目录。离线可先选 `pilot`。

Both the source package and the reader’s `examples.zip` include the pinned configuration and 19 example files. They supply all inputs for 138 of the 169 experiments. The other 31 need the upstream `i10.aig` file beside `abc.rc`. Choose `pilot` to start offline.

## 证据 · Evidence

[处理函数](../data/evidence/handlers.json) 覆盖 799 个内置入口和 28 份脚本定义。代码中列出的符号可能来自声明、条件分支或调用点。运行时获取 795 条内置命令的[帮助](../data/evidence/usage.json)，另存 3 条[扩展帮助](../data/evidence/advanced.json)。`l2ssim`、`testcolor`、`minisat` 和 `minisimp` 没有独立帮助记录。字母表、打印文本、处理分支和后端行为可能不同。

The [handler snapshot](../data/evidence/handlers.json) covers 799 built-ins and 28 script definitions. Linked symbols can be declarations, guarded branches or call sites. Captures include 795 usage responses plus three extended help screens. No standalone usage was recorded for the four names above. Help strings and accepted flags cannot by themselves establish backend behavior.

50 条核心命令有 100 个实测例子，其余 777 条参考页有 544 个实测例子。`&mulfind3`、`&trace`、`|merge` 和 `|test` 的空操作也有执行记录。`&speci` 与 `&semi` 展示候选不足时的提前返回。另有 215 条只给出条件示例，18 条不提供可运行例子。条件示例使用文本围栏，不纳入自动重放。未逐一验证所有开关组合、外部工具、其他平台、前端依赖或异常输入。对照实验独立于页面示例。

There are 100 examples with result checks for 50 core commands and 544 recorded runs for the other 777 guides. Four of those runs exercise no-op entries. Two more, `&speci` and `&semi`, demonstrate early returns when no useful candidates remain. The 215 conditional examples are excluded from replay. Another 18 entries are restricted. Flag combinations, external programs, other platforms and malformed inputs are not exhaustively validated. The 169 comparison runs form a separate dataset.

[`write_book`](../docs/zh/commands/write_book.md) 仅供查阅。相同的单门输入在 80 个独立进程中有 77 次正常退出、3 次触发断言，均留下六个文件。详见[导出记录](../data/evidence/write_book.json)。

[`write_book`](../docs/en/commands/write_book.md) is excluded from replay. With the same single-gate input, 77 of 80 processes exited normally and three hit an assertion. All left six files behind. See the [export records](../data/evidence/write_book.json).

## 如何读参数表 · Reading the options

**不生效**表示命令接受这个参数，但它没有改变表中所说的操作。例如 `&sat3 -i` 仍然只给出一个总结果。若要逐个查看输出，请用 `&sat3 -s`。帮助文本保留在[原始记录](../data/evidence/usage.json)中。

**No effect** means the parser accepts a flag but it does not change the stated operation. For example, `&sat3 -i` still reports one overall result. Use `&sat3 -s` to check individual outputs. The [captured help](../data/evidence/usage.json) preserves the original wording.

## 发布 · Distribution

发布脚本只选取手册、示例、证据、构建脚本和随附声明。打包时拒绝常见用户目录、邮箱和令牌模式。归档不含旧稿正文、版本库、ABC 可执行文件或上游设计 `i10.aig`。历史路径与哈希供迁移核对。站点只需 `site/index.html`。

The release excludes draft bodies, Git metadata, ABC binaries and the upstream `i10.aig` design. The packager checks common local-path, contact and secret patterns. Historical paths and hashes support migration checks. Serve only `site/index.html`.

GitHub Pages 工作流默认不会部署。仓库设置中选择 GitHub Actions，设置变量 `HANDBOOK_PAGES` 为 `enabled`，再从 `main` 手动运行 `Publish handbook` 才可部署。启用前需先核对仓库和站点可见性。

Pages deployment is opt-in. Review visibility, select GitHub Actions as the Pages source, set `HANDBOOK_PAGES` to `enabled` and manually dispatch `Publish handbook` from `main`. The automatic checks only build and test the handbook.
