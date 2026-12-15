# ABC Command Handbook

**[Command index](docs/en/index.md)** · [Learning paths](docs/en/paths.md) · [Experiments](docs/en/experiments.md) · [Glossary](docs/en/glossary.md) · [简体中文](README.zh-CN.md)

A practical guide to logic synthesis and formal verification with [Berkeley ABC](https://github.com/berkeley-abc/abc). Look up a command, see what it changes in a circuit, and learn how to check the result.

**827 command guides** · **644 worked examples** · **169 comparison runs**

## Can you shorten a path without adding gates?

On [`pilot.blif`](examples/pilot.blif), [`balance`](docs/en/commands/balance.md) cuts the longest logic path from **7 levels to 4** while keeping the AND count at 20. Allowing duplication with `-d` costs one extra node without reducing depth any further.

![Measured on pilot.blif. After strash, 7 levels and 20 ANDs. Balance gives 4 and 20. Balance with duplication gives 4 and 21.](docs/assets/pilot-en.svg)

### Try it in ABC

With [ABC installed](reports/reproduction.md), start `abc -s` in the directory containing `examples/`. Paste these six lines at the ABC prompt.

```abc
read examples/pilot.blif
strash
print_stats
balance
print_stats
cec examples/pilot.blif
```

Compare `and` and `lev` in the two [`print_stats`](docs/en/commands/print_stats.md) reports. The final [`cec`](docs/en/commands/cec.md) check should print `Networks are equivalent.` This confirms that the circuit still produces the same outputs for every input.

To try the third row, start again and replace `balance` with `balance -d`. [Compare the same options on five circuits](docs/en/commands/balance.md#controlled-comparison).

## Find the right command

| I want to… | Start here |
| --- | --- |
| Load a circuit and inspect its logic | [`read`](docs/en/commands/read.md) · [`strash`](docs/en/commands/strash.md) · [`print_stats`](docs/en/commands/print_stats.md) |
| Reduce gate count or logic depth | [`rewrite`](docs/en/commands/rewrite.md) · [`balance`](docs/en/commands/balance.md) · [`resyn2`](docs/en/commands/resyn2.md) |
| Move between the current network and the GIA workspace | [`&get`](docs/en/commands/gia-get.md) · [`&ps`](docs/en/commands/gia-ps.md) · [`&put`](docs/en/commands/gia-put.md) |
| Map logic to FPGA lookup tables | [`if`](docs/en/commands/if.md) · [`&if`](docs/en/commands/gia-if.md) |
| Check equivalence or find a counterexample | [`cec`](docs/en/commands/cec.md) · [`sat`](docs/en/commands/sat.md) · [`pdr`](docs/en/commands/pdr.md) |

**Reading a script?** The prefix matters. `if` maps the current network, while `&if` works on the GIA graph. Even `&if -h` runs a mapping operation. Check [the option table](docs/en/commands/gia-if.md#options) before trying a flag.

## Read offline

Open `ABC-Handbook.html` directly if you have the standalone file or the packaged `ABC-Handbook.zip`. Search for `rw -z`, `&if -K 4`, or `counterexample`. Select **Run examples** for the circuit files, or **中文** to switch languages on the current page.

A Git checkout or GitHub source archive contains the [Markdown handbook](docs/en/index.md). To build the searchable reader, run these commands from the repository root with Python 3.12.

```sh
python -m pip install -r requirements.txt
python scripts/preview.py site/index.html
```

Open `site/index.html` in a browser. Reading the handbook requires no ABC installation or local server.

## Coverage and contributions

[Browse the catalog](data/catalog.csv) or [see how coverage is counted](reports/coverage.md). Of the 827 guides, 594 have worked examples, 215 require extra inputs or setup, and 18 describe restricted commands. The reference follows [ABC 564d3abc](https://github.com/berkeley-abc/abc/tree/564d3abc8d9b6d68d37e4a588318a4a951d14708).

Found a flag that behaves differently? [Check the recorded runs](reports/reproduction.md) and [contribute a correction](CONTRIBUTING.md).

---

Independent reference for Berkeley ABC. [MIT license](LICENSE) · [ABC copyright notice](ABC-COPYRIGHT.txt)
