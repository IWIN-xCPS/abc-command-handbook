# `print_delay`

[简体中文](../../zh/commands/print_delay.md)

Trace a critical path in a standard-cell network. Map with a library first, then optionally constrain the output and input names. The example has no complete timing constraints. Its large negative slack is a sentinel.

![Trace from input b → Read cumulative arrivals → Arrival at match · On pilot, one AND2 contributes 1.0 and three AND3 stages contribute 1.3 each. The final arrival is 1.0 + 3 × 1.3 = 4.9.](../figures/print_delay.svg)

## When to use

Before running the example · [`read_genlib`](read_genlib.md) → [`read`](read.md) → [`strash`](strash.md) → [`map`](map.md)

## Quick start

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
map
print_delay
```

Example output

```text
Critical path from PI "b" to PO "match":
Level   0 : Primary input "b".   Arrival time =   0.0.
Level   1 :        n14/A    (AND2)   Arrival =   1.0.   I/O times: (0.0, 0.0 -> 1.0)
…
Level   4 :        n17/A    (AND3)   Arrival =   4.9.   I/O times: (3.6, 0.0, 0.0 -> 4.9)
Level   5 : Primary output "match".   Required time = -1000000000.0.  Path slack = -1000000000.0.
```

## How it works

The critical path here starts at input `b` and ends at output `match`. Inspect which stage contributes the most delay.

A cell library associates Boolean functions with gates, areas and timing models. Available functions and input polarity affect feasible matches.

## Options

```text
print_delay [-h] <CO_name> <CI_name>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

Check the library format and drive conditions. Area and delay are comparable only under a consistent model.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L121) · [`Abc_CommandPrintDelay`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1859)

Symbols in the handler · [`Nm_ManFindIdByName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1894) · [`Abc_NtkObj`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1898) · [`Abc_NtkDelayTrace`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1919)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
