# Coverage and limitations

[简体中文](coverage.zh-CN.md)

The [catalog](../data/catalog.csv) records example verification separately from bilingual file coverage in [index.csv](../data/index.csv). All 288 [historical gaps](../data/old-gaps.csv) now have pages. The [current missing list](../data/missing.csv) has only a header. See the [migration notes](inventory.md) and [counts by group](../data/coverage.csv).

## Names and scope

| Measure | Count |
| --- | ---: |
| Legacy files / matched entries | 591 / 539 |
| Former gaps / missing today | 288 / 0 |
| Duplicate groups / extra files | 42 / 43 |
| Unresolved old files | 9 |
| Built-in names / canonical entries | 814 / 799 |
| RC definitions / canonical scripts | 112 / 28 |
| Unresolved RC definitions | 8 |
| In depth / standard / quick | 11 / 732 / 84 |
| Tested / conditional / limited | 594 / 215 / 18 |
| Illustrated / interactive subset | 797 / 50 |

786 commands have circuit diagrams, annotated script sequences or side-by-side comparisons, including 39 with switchable examples. Another 11 have interactive experiments. Small circuits illustrate the underlying idea. For measured results, see the recorded examples. The 30 text-only entries include simple session commands and handlers without a reliable result. See the `skip` rows in [ABC9](../data/visual-abc9.tsv), [synthesis and verification](../data/visual-algorithms.tsv) and [interfaces](../data/visual-interfaces.tsv) for individual reasons.

The scope follows the pinned Windows build and its configuration. The prefixes `&`, `%`, `@` and `|` distinguish workspaces. Built-in aliases share a page based on registration and handler identity. Presets retain their arguments and independent scripts retain their expansions. The [migration map](../data/migration.csv) records legacy paths and blob identifiers.

The [earlier static inventory](../data/reference/previous.csv) has 849 names. The current inventory has 917 before canonicalization, with nine overlaps between runtime names and RC definitions. The 71 current-only and three earlier-only spellings reflect different collection methods and builds as well as possible source changes.

## Example inputs

Both the source package and the reader’s `examples.zip` include the pinned configuration and 19 example files. They supply all inputs for 138 of the 169 experiments. The other 31 need the upstream [`i10.aig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/i10.aig) file beside `abc.rc`. Choose `pilot` to start offline.

## Evidence

The [handler snapshot](../data/evidence/handlers.json) covers 799 built-ins and 28 script definitions. Linked symbols can be declarations, guarded branches or call sites. Captures include 795 usage responses plus three extended help screens. No standalone usage was recorded for `l2ssim`, `testcolor`, `minisat` or `minisimp`. Help strings and accepted flags cannot by themselves establish backend behavior.

There are 100 examples with result checks for 50 core commands and 544 recorded runs for the other 777 guides. Four of those runs exercise no-op entries. Two more, `&speci` and `&semi`, demonstrate early returns when no useful candidates remain. The 215 conditional examples are excluded from replay. Another 18 entries are restricted. Flag combinations, external programs, other platforms and malformed inputs are not exhaustively validated. The 169 comparison runs form a separate dataset.

[`write_book`](../docs/en/commands/write_book.md) is excluded from replay. With the same single-gate input, 77 of 80 processes exited normally and three hit an assertion. All left six files behind. See the [export records](../data/evidence/write_book.json).

## Reading the options

**No effect** means the parser accepts a flag but it does not change the stated operation. For example, `&sat3 -i` still reports one overall result. Use `&sat3 -s` to check individual outputs. The [captured help](../data/evidence/usage.json) preserves the original wording.

## Distribution

The release excludes draft bodies, Git metadata, ABC binaries and the upstream `i10.aig` design. The packager checks common local-path, contact and secret patterns. Historical paths and hashes support migration checks.

The offline reader from `scripts/preview.py` is a self-contained HTML file. For the website built by `scripts/website.py`, publish the entire output directory, including the command pages, scripts, styles, diagrams and downloads.

With a public repository, GitHub Actions as the Pages source and `HANDBOOK_PAGES` set to `enabled`, each push to `main` triggers [Publish handbook](../.github/workflows/pages.yml). It deploys the site after the checks pass. You can also run it manually on `main`. See [website preview and deployment](../CONTRIBUTING.md#website-preview-and-deployment).
