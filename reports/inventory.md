# Migration and coverage

[简体中文](inventory.zh.md)

Of 591 legacy documents, 582 match 539 entries. The remaining nine refer to eight names unavailable in this build. All 288 entries absent from the old collection now have both language versions. The [catalog](../data/catalog.csv) records current coverage and the [migration map](../data/migration.csv) preserves source paths and blob identifiers.

## How names resolve

| Check | Count | Evidence |
| --- | ---: | --- |
| Registered names | 814 | [Runtime list](../data/builtins.csv) |
| Distinct built-ins | 799 | [Handlers and registration sites](../data/evidence/handlers.json) |
| Configuration entries | 112 | [Aliases, presets and scripts](../data/aliases.csv) |
| Distinct scripts | 28 | [Configuration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc) |
| Resolved names | 909 | 814 + 112 − 9 overlaps − 8 unresolved definitions |
| Bilingual entries | 827 | [799 + 28](../data/coverage.csv) |

A shared filename can hide different workspaces. The registry gives `dch` and `&dch` separate entries. The shorthand `b` shares the handler and registration flags of `balance`. Presets retain their arguments, so `rwz` appears under `rewrite` with `-z`. The two Glucose commands have different translation units and option sets despite matching handler names.

The 32 scripts contain three repeated expansions, `r2rs` for `resyn2rs`, `c2rs` for `compress2rs` and `fix_blif` for `blif2aig`. The script `trt` depends on unresolved `tr0` and `tr1`. This leaves 28 distinct executable definitions.

## Reading the migration map

The 42 groups of duplicates account for 43 extra files. The `primary` row identifies a historical source, `merge` marks another source for the same entry and `hold` preserves an unmatched record. Source ranking uses names, headings and paths. Readers can trace each decision in the [collision table](../data/filename-collisions.csv) or [unmatched list](../data/unresolved.csv).

| Unmatched names | Files | Notes |
| --- | ---: | --- |
| `&cut`, `&lut` | 2 | Related entries include `&cuts` and `&if`. No aliases were inferred. |
| `restructure` | 2 | [Disabled registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L110) · Affects both `re` and `rez`. |
| `fpga`, `smap` | 2 | Disabled registrations for [fpga](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L103) and [smap](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L87). |
| `&mfsd`, `mfs3` | 2 | The earlier handlers correspond to [`&mfs2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L79-L81) and [`mfsmap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L75). |
| `mfse` | 1 | No matching registration was found. |
