# 旧稿归并与命令覆盖 · Migration and coverage

　　**591 份旧稿对应 539 个现有条目。** 其中 582 份匹配到当前命令，另有 9 份涉及 8 个未注册名称。归并时以实际注册、处理函数和脚本展开式判断命令身份。旧稿没有覆盖的 288 个条目现已补齐。参见[当前目录](../data/catalog.csv)和[逐稿映射](../data/migration.csv)。

Of 591 legacy documents, 582 match 539 entries. The remaining nine refer to eight names unavailable in this build. All 288 entries absent from the old collection now have both language versions. The [catalog](../data/catalog.csv) records current coverage and the [migration map](../data/migration.csv) preserves source paths and blob identifiers.

## 名称如何归并 · How names resolve

| 核对项 · Check | 数量 · Count | 依据 · Evidence |
| --- | ---: | --- |
| 内置注册名 · Registered names | 814 | [运行时清单 · Runtime list](../data/builtins.csv) |
| 独立内置命令 · Distinct built-ins | 799 | [处理函数与注册位置 · Handlers and registration sites](../data/evidence/handlers.json) |
| 配置定义 · Configuration entries | 112 | [66 个短名、14 个预设、32 个脚本 · Aliases, presets and scripts](../data/aliases.csv) |
| 独立脚本 · Distinct scripts | 28 | [配置原文 · Configuration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc) |
| 可解析名称 · Resolved names | 909 | 814 + 112 − 9 个重名 − 8 个缺依赖的名称 · 9 overlaps and 8 unresolved definitions |
| 双语条目 · Bilingual entries | 827 | [799 + 28](../data/coverage.csv) |

　　同名文件可能描述不同工作区。`dch` 和 `&dch` 各自注册，分别保留。`b` 与 `balance` 共用处理函数和注册标记，合并到同一页。`rwz` 的展开式含 `-z`，可在 `rewrite` 页查到。仅凭函数同名也可能误判，例如 [`&glucose`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/glucose/AbcGlucoseCmd.cpp#L60-L90) 和 [`&glucose2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/glucose2/AbcGlucoseCmd2.cpp#L60-L90) 分属不同源文件，参数表也不同。

A shared filename can hide different workspaces. The registry gives `dch` and `&dch` separate entries. The shorthand `b` shares the handler and registration flags of `balance`. Presets retain their arguments, so `rwz` appears under `rewrite` with `-z`. The two Glucose commands have different translation units and option sets despite matching handler names.

　　32 个多步脚本中，`r2rs`、`c2rs` 和 `fix_blif` 分别与 `resyn2rs`、`compress2rs` 和 `blif2aig` 的定义相同。`trt` 依赖无法解析的 `tr0` 和 `tr1`。其余 28 份独立定义各有一页。

The 32 scripts contain three repeated expansions, `r2rs` for `resyn2rs`, `c2rs` for `compress2rs` and `fix_blif` for `blif2aig`. The script `trt` depends on unresolved `tr0` and `tr1`. This leaves 28 distinct executable definitions.

## 旧稿去向 · Reading the migration map

　　[42 组重复旧稿](../data/duplicates.csv)共多出 43 个入口。`primary` 标识每组用于溯源的首选旧稿，`merge` 指向同一目标的其他旧稿，`hold` 保留未匹配线索。按名称、标题、源码路径与文件路径选出的底稿只用于追踪来源。另见[同名文件](../data/filename-collisions.csv)和[未匹配清单](../data/unresolved.csv)。

The 42 groups of duplicates account for 43 extra files. The `primary` row identifies a historical source, `merge` marks another source for the same entry and `hold` preserves an unmatched record. Source ranking uses names, headings and paths. Readers can trace each decision in the [collision table](../data/filename-collisions.csv) or [unmatched list](../data/unresolved.csv).

| 未匹配名称 · Unmatched names | 份数 · Files | 线索 · Notes |
| --- | ---: | --- |
| `&cut`、`&lut` | 2 | 相关条目可查 `&cuts` 和 `&if`，两者均保留原名。Related entries include `&cuts` and `&if`. No aliases were inferred. |
| `restructure` | 2 | [注册被注释 · Disabled registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L110) · 影响 `re`、`rez` · Affects both aliases. |
| `fpga`、`smap` | 2 | 注册被注释 · Disabled registrations for [fpga](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L103) and [smap](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L87). |
| `&mfsd`、`mfs3` | 2 | 旧稿所指函数分别见 [`&mfs2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L79-L81) 和 [`mfsmap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L75)。The links trace the handlers described in the old documents. |
| `mfse` | 1 | 未查到同名注册。No matching registration was found. |
