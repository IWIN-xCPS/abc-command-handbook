# `&lms`

[简体中文](../../zh/commands/gia-lms.md)

Reduce GIA depth with local alternatives and recover area using sharing estimates. Use `-D` to stop at a target depth.

![Local alternatives → Target shorter paths → Recover area via sharing](../figures/gia-lms.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&lms -v
&ps
```

Example output

```text
LMS: using built-in generated library (673080 bytes); exact winner cache enabled.
LMS cuts: 98 pairs, 91 truths, 65 retained; 2 live cut sets, 0.00 MiB; 0.000 s.
LMS target profiles: 65 bindings, 1442 representatives retain 1442 structural alternatives.
…
LMS target: 20 -> 19 ANDs; depth 7 -> 4 (target 4); 4 replacements; 1442 candidates. Cuts 0.025 s; total 0.026 s.
pilot    : i/o =     10/      3  and =      19  lev =    4 (   4.00)  mem = 0.00 MB
```

## How it works

The run examined 1,442 candidates, applied four replacements and saved one AND overall. A replacement can shorten a path without eliminating a gate.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&lms [-D num] [-CBIEPLM num] [-xvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-D num` | stop reducing depth at this bound; -1 = no stopping bound | — |
| `-C num` | retained cuts per node | 8 |
| `-B num` | recollect zero-slack macros with this cut budget; 0 = disabled | 0 |
| `-I num` | sharing-estimate rounds | 4 |
| `-E num` | ranked exact-area trials per root; 0 = exhaustive | 16 |
| `-P num` | maximum collect/select passes; stop without area gain | 1 |
| `-L num` | deadline DP: 0 = dense, 1 = lazy, 2 = adaptive | 2 |
| `-M num` | deadline-table budget in MiB; 0 = unlimited | 1024 |
| `-x` | derive/optimize a native Xor-AIG; AND and XOR each cost one gate/level | — |
| `-v` | print timing, memory, and optimization statistics | — |
| `-h` | print usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L115) · [`Abc_CommandLmsTarget`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1658)

Symbols in the handler · [`Abc_NtkRecIsRunning3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1688) · [`Abc_NtkRecStartBuiltin3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1688) · [`Lms_TargetPerformEx`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1689) · [`Gia_ManLevelNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1693) · [`Gia_ManAndNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1706)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
