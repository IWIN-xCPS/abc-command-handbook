# `&decpla`

[简体中文](../../zh/commands/gia-decpla.md)

Decompose and verify an explicit `.type fr` PLA.

![PLA with .type fr → Decompose on and off sets → Check the decomposition](../figures/gia-decpla.svg)

## When to use

Multiple attempts prefer fewer ANDs, with depth breaking ties.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
&decpla -K 2 explicit-fr.pla
```

## How it works

`-O 1` synthesizes outputs separately to rank them by increasing AND count. The order changes what later outputs can reuse while the final pins retain file order.

A PLA describes two-level logic using input cubes and output masks. A cube with free literals can cover several minterms.

## Options

```text
&decpla [-KOSQCN num] [-o file] [-pcmbrwxh] <file> [file2]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-p` | only validate and print PLA statistics; leave the current AIG unchanged | — |
| `-m` | minimize each output support using weighted separation | — |
| `-b` | use input-order deletion for support minimization (incompatible with -S) | — |
| `-S num` | unsigned support/grouping seed | 0 |
| `-Q num` | independent output-order seed (requires -O 3) | — |
| `-o file` | write the FR PLA to a new file, preserving its interface | — |
| `-C num` | final verification conflict limit per SAT query | 10000 |
| `-N num` | committed AND limit, excluding speculative nodes | 200000 |
| `-K num` | decomposition attempts with consecutive seeds | 1 |
| `-O num` | output synthesis order | 0 |
| `-r` | disable completed-function reuse | — |
| `-c` | verify the current combinational &-space AIG against the PLA (positional) | — |
| `-w` | toggle weak AND/OR decomposition | yes |
| `-x` | toggle XOR decomposition | yes |
| `-h` | print the command usage | — |

## Pitfalls

Distinguish free input literals from output don’t-cares. Check the declared cover type and output phase.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/bool/decpla/decplaCom.c#L157) · [`Decpla_Command`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/bool/decpla/decplaCom.c#L27)

Symbols in the handler · [`Decpla_OptionsDefault`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/bool/decpla/decplaCom.c#L35) · [`Decpla_Read`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/bool/decpla/decplaCom.c#L80) · [`Decpla_SupportSize`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/bool/decpla/decplaCom.c#L82) · [`Decpla_Verify`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/bool/decpla/decplaCom.c#L86) · [`Decpla_Decompose`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/bool/decpla/decplaCom.c#L97)

[`read_pla`](read_pla.md) · [`sop`](sop.md) · [`print_stats`](print_stats.md) · [Glossary](../glossary.md)
