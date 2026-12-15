# 旧稿归并与命令覆盖

[English](inventory.md)

　　**591 份旧稿对应 539 个现有条目。** 其中 582 份匹配到当前命令，另有 9 份涉及 8 个未注册名称。归并时以实际注册、处理函数和脚本展开式判断命令身份。旧稿没有覆盖的 288 个条目现已补齐。参见[当前目录](../data/catalog.csv)和[逐稿映射](../data/migration.csv)。

## 名称如何归并

| 核对项 | 数量 | 依据 |
| --- | ---: | --- |
| 内置注册名 | 814 | [运行时清单](../data/builtins.csv) |
| 独立内置命令 | 799 | [处理函数与注册位置](../data/evidence/handlers.json) |
| 配置定义 | 112 | [66 个短名、14 个预设、32 个脚本](../data/aliases.csv) |
| 独立脚本 | 28 | [配置原文](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc) |
| 可解析名称 | 909 | 814 + 112 − 9 个重名 − 8 个缺依赖的名称 |
| 双语条目 | 827 | [799 + 28](../data/coverage.csv) |

　　同名文件可能描述不同工作区。`dch` 和 `&dch` 各自注册，分别保留。`b` 与 `balance` 共用处理函数和注册标记，合并到同一页。`rwz` 的展开式含 `-z`，可在 `rewrite` 页查到。仅凭函数同名也可能误判，例如 [`&glucose`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/glucose/AbcGlucoseCmd.cpp#L60-L90) 和 [`&glucose2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/glucose2/AbcGlucoseCmd2.cpp#L60-L90) 分属不同源文件，参数表也不同。

　　32 个多步脚本中，`r2rs`、`c2rs` 和 `fix_blif` 分别与 `resyn2rs`、`compress2rs` 和 `blif2aig` 的定义相同。`trt` 依赖无法解析的 `tr0` 和 `tr1`。其余 28 份独立定义各有一页。

## 旧稿去向

　　[42 组重复旧稿](../data/duplicates.csv)共多出 43 个入口。`primary` 标识每组用于溯源的首选旧稿，`merge` 指向同一目标的其他旧稿，`hold` 保留未匹配线索。按名称、标题、源码路径与文件路径选出的底稿只用于追踪来源。另见[同名文件](../data/filename-collisions.csv)和[未匹配清单](../data/unresolved.csv)。

| 未匹配名称 | 份数 | 线索 |
| --- | ---: | --- |
| `&cut`、`&lut` | 2 | 相关条目可查 `&cuts` 和 `&if`，两者均保留原名。 |
| `restructure` | 2 | [注册被注释](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L110) · 影响 `re`、`rez` |
| `fpga`、`smap` | 2 | 注册被注释，见 [fpga](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L103) and [smap](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L87). |
| `&mfsd`、`mfs3` | 2 | 旧稿所指函数分别见 [`&mfs2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L79-L81) 和 [`mfsmap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L75)。 |
| `mfse` | 1 | 未查到同名注册。 |
