# `espresso`

[简体中文](../../zh/commands/espresso.md)

Minimize two-level logic with Espresso on a PLA file. Inspect the resulting cover for merged input patterns.

![Original PLA → Merge adjacent OR patterns → Minimized cover · The OR output is high whenever either input is 1. A dash leaves the other input free. The AND output still needs 11.](../figures/espresso.svg)

## When to use

Use it to look for a smaller set of product terms for the same output functions in a PLA file.

## Quick start

```abc
espresso examples/lab/logic.pla
```

Example output

```text
.i 2
.o 2
.ilb a b
…
1- 01
.e
```

## How it works

The line `.ob and or` sets output order. Row `-1 01` contributes to the OR on-set whenever the second input is high.

A PLA describes two-level logic using input cubes and output masks. A cube with free literals can cover several minterms.

## Options

```text
espresso [options] [file [file2]]
```

Espresso has its own parser. Run `espresso -h` for the subcommands and strategies. Some require two files. A dash means the help omits the default.

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-d` | Enable debugging | — |
| `-e opt` | Choose a minimization option such as `fast` or `strong` | — |
| `-o type` | Select an output format such as `f`, `fd` or `eqntott` | — |
| `-r n-m` | Limit the zero-based variable range for `d1merge` and `minterms` or output range for `opoall` | — |
| `-s` | Print a short execution summary | — |
| `-t` | Trace the steps of the computation | — |
| `-x` | Suppress printing the solution | — |
| `-v type` | Select a category of verbose diagnostics | — |
| `-D cmd` | Select a subcommand such as `exact` for exact minimization, `verify` to compare two files or `stats` for statistics | — |
| `-h` | List usage, subcommands and strategy choices | — |
| `-S n` | Choose a strategy specific to the subcommand. For `opoall`, 0 selects ordinary minimization and 1 selects exact minimization | — |

## Pitfalls

Distinguish free input literals from output don’t-cares. Check the declared cover type and output phase.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L141) · [`Abc_CommandEspresso`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2853) · [Option parser](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/misc/espresso/main.c#L127) · [Option handling](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/misc/espresso/main.c#L221)

Symbols in the handler · [`Espresso_Main`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2855)

[`read_pla`](read_pla.md) · [`sop`](sop.md) · [`print_stats`](print_stats.md) · [Glossary](../glossary.md)
