# `ext_seq_dcs`

[简体中文](../../zh/commands/ext_seq_dcs.md)

Extract unreachable states of a sequential AIG as external don’t-cares. Reevaluate them if reset conditions change.

![Sequential AIG → Find unreachable states → External don’t-cares](../figures/ext_seq_dcs.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

Aliases and shortcuts · `esd`

## Quick start

```abc
read examples/flows/safe.blif
strash
ext_seq_dcs
print_stats
```

Example output

```text
interlock                     : i/o =    1/    1  lat =    2  and =      3  lev =  1
exdc                          : i/o =    2/    3  lat =    0  nd =     3  edge =      4  cube =     3  lev = 2
```

## How it works

The interlock cannot reach a state with both bits high. The separate `exdc` line reports two inputs, matching the two state dimensions.

Register outputs supply the present state and their inputs define the next state. Identical combinational logic can produce different traces under different reset values.

## Options

```text
ext_seq_dcs [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | prints verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Separate ports from register boundaries. Track state correspondence and check changes under sequential semantics.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L83) · [`Abc_CommandExtSeqDcs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L133)

Symbols in the handler · [`Abc_NtkExtractSequentialDcs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L138)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
