# `stochmap`

[简体中文](../../zh/commands/stochmap.md)

Apply a supplied synthesis script to random partitions of a mapped network. Use a trusted script and bound concurrency and time.

![Mapped network → Form random partitions → Run script per partition](../figures/stochmap.svg)

## When to use

Before running the example · [`read_genlib`](read_genlib.md) → [`read`](read.md) → [`strash`](strash.md) → [`map`](map.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
map
stochmap -I 1 -T 5 -v phase_map
```

## How it works

With `-v`, check the `Using` line. If a small example reports `0 -> 0 partitions`, no partition ran the script, so unchanged area tells you little about its effectiveness.

A cell library associates Boolean functions with gates, areas and timing models. Available functions and input polarity affect feasible matches.

## Options

```text
stochmap [-NITSP <num>] [-ovh] <script>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N <num>` | the max support size of a partition | 14 |
| `-I <num>` | the number of optimization iterations | 1 |
| `-T <num>` | the timeout in seconds (0 = no timeout) | 0 |
| `-S <num>` | user-specified random seed (0 <= num <= 100) | 0 |
| `-P <num>` | the number of concurrent processes (1 <= num <= 100) | 1 |
| `-o` | toggle using overlapping partitions | no |
| `-v` | toggle printing optimization summary | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the library format and drive conditions. Area and delay are comparable only under a consistent model.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L82) · [`Abc_CommandStochMap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1213)

Symbols in the handler · [`Mio_IntallAndLibrary`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1216) · [`Abc_NtkStochMap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1217) · [`Abc_NtkDarAmap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1298) · [`Amap_ManSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1300) · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1327)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
