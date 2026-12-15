# `&test`

[简体中文](../../zh/commands/gia-test.md)

Access the GIA test entry. Supplying an AIGER file reads a second graph and updates combinational output phases in the current graph.

![Second AIGER design → Read reference graph → Update GIA output phases](../figures/gia-test.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read examples/pilot.blif
strash
&get
&test alternate.aig
```

## How it works

The update affects combinational output phases. Match output counts and order before supplying a reference. The handler does not check that reading the reference succeeded before calling the update routine. Check the file with `&read` in a separate process first.

Diagnostic entry points often depend on internal objects. Use a small design to isolate a stage and trace the corresponding handler branch.

## Options

```text
&test [-FW num] [-svh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-W num` | the number of machine words | 1000 |
| `-P num` | Source · Read the process count. No subsequent use was found | — |
| `-F num` | the number of timeframes | 5 |
| `-s` | **No effect.** Does not change the test. | — |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Keep the original input and use a separate process. Experimental paths can be incomplete or write diagnostic files.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L92) · [`Abc_CommandAbc9Test`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L2394)

Symbols in the handler · [`Gia_ManPrintArray`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L2396) · [`Gia_ManPerformNewResub`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L2397) · [`Gia_RsbEnumerateWindows`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L2398) · [`Gia_ManSumTotalOfSupportSizes`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L2399) · [`Abc_Tt6MinTest2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L2400)

[`help`](help.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
