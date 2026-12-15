# ABC Command Handbook

A searchable reference for **827 [Berkeley ABC](https://github.com/berkeley-abc/abc) commands**. Look up a line from a synthesis or verification script, unpack its options, and learn how to read the output.

**[Read online](https://iwin-xcps.github.io/abc-command-handbook/)** · [Command index](docs/en/index.md) · [Learning paths](docs/en/paths.md) · [Glossary](docs/en/glossary.md) · [Experiments](docs/en/experiments.md) · [Offline reader](#offline-reader) · [简体中文](README.zh-CN.md)

## Reading a script?

Paste `&if -K 4` into the [handbook search box](https://iwin-xcps.github.io/abc-command-handbook/) and press **Enter**, or [open the `&if` guide](https://iwin-xcps.github.io/abc-command-handbook/commands/gia-if.html). You can explore the command without installing ABC.

[![The offline reader finds &if from the full line, shows the four-input LUT diagram and links to options, pitfalls and source code.](docs/assets/reader-en.png)](docs/en/commands/gia-if.md)

| Question | Where to look |
| --- | --- |
| Can I drop the `&`? | [When to use](docs/en/commands/gia-if.md#when-to-use) explains which workspace to check. `&if` reads the GIA graph. [`if`](docs/en/commands/if.md) reads the current network. |
| What does `-K 4` limit? | [Options](docs/en/commands/gia-if.md#options) lists the maximum inputs per lookup table (LUT). In the reader, switch between `K = 3` and `K = 4` to see how the same expression fits. |
| Why does `&ps` print two depths? | [Quick start](docs/en/commands/gia-if.md#quick-start) shows where to find each one. The first `lev` describes the underlying graph. The `Mapping` line gives the LUT depth. |

**Found a short name?** Search for `rwz` to open [`rewrite`](docs/en/commands/rewrite.md#when-to-use). The supplied [`abc.rc`](abc.rc) expands it to `rewrite -z`. The [option table](docs/en/commands/rewrite.md#options) explains why a rewrite can be useful even when it saves no nodes.

## Find the right command

| I want to… | Start here |
| --- | --- |
| Load a circuit and inspect its logic | [`read`](docs/en/commands/read.md) · [`strash`](docs/en/commands/strash.md) · [`print_stats`](docs/en/commands/print_stats.md) |
| Reduce gate count or logic depth | [`rewrite`](docs/en/commands/rewrite.md) · [`balance`](docs/en/commands/balance.md) · [`resyn2`](docs/en/commands/resyn2.md) |
| Move between the current network and the GIA workspace | [`&get`](docs/en/commands/gia-get.md) · [`&ps`](docs/en/commands/gia-ps.md) · [`&put`](docs/en/commands/gia-put.md) |
| Map logic to FPGA lookup tables | [`if`](docs/en/commands/if.md) · [`&if`](docs/en/commands/gia-if.md) |
| Check equivalence or find a counterexample | [`cec`](docs/en/commands/cec.md) · [`sat`](docs/en/commands/sat.md) · [`pdr`](docs/en/commands/pdr.md) |

## Explore a circuit

[797 guides](reports/coverage.md) include diagrams in both languages. The online and offline readers also let you compare cases in all 50 core guides.

- [`strash`](https://iwin-xcps.github.io/abc-command-handbook/commands/strash.html) · Can two ANDs share a node if you swap their inputs? What if you invert one edge?
- [`bmc`](https://iwin-xcps.github.io/abc-command-handbook/commands/bmc.html) · Follow two registers to see why one more frame reveals a counterexample.
- [`&ps`](https://iwin-xcps.github.io/abc-command-handbook/commands/gia-ps.html) · Compare graph depth with LUT depth in the same report.

## Website preview

Browse by task, search full command lines or jump to a lesson. Press `/` to search and use the arrow keys to select a result. Try `reduce logic depth` or `rwz`.

To preview the static site from a checkout, run the following in the repository root with Python 3.12. Choose a new or empty output directory.

```sh
python -m pip install -r requirements.txt
python scripts/website.py build/web
```

Open `build/web/index.html`. Each command has a shareable page under `commands/`, such as `commands/gia-if.html`. The site also includes a single-file download for offline use.

## Offline reader

Use **Download offline handbook** on the [homepage](https://iwin-xcps.github.io/abc-command-handbook/) and open `ABC-Handbook.html` in your browser. Select **Run examples** for the circuit files, or **中文** to switch languages on the current page.

To build only the offline file from a checkout, run the following from the repository root with Python 3.12.

```sh
python -m pip install -r requirements.txt
python scripts/preview.py site/index.html
```

Open `site/index.html` in a browser. Reading the handbook requires no ABC installation or local server.

## Coverage and contributions

[Browse the catalog](data/catalog.csv) or [see how coverage is counted](reports/coverage.md). The handbook includes 644 worked examples across 594 guides. Of the remaining guides, 215 require extra inputs or setup, and 18 describe restricted commands. The reference follows [ABC 564d3abc](https://github.com/berkeley-abc/abc/tree/564d3abc8d9b6d68d37e4a588318a4a951d14708).

Found a flag that behaves differently? [Check the recorded runs](reports/reproduction.md) and [contribute a correction](CONTRIBUTING.md).

---

Independent reference for Berkeley ABC. [MIT license](LICENSE) · [ABC copyright notice](ABC-COPYRIGHT.txt)
