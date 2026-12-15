# `print_status`

[简体中文](../../zh/commands/print_status.md)

Check the last verification result and see whether a counterexample was found.

![A counterexample exists → Track qr for two clocks → Output 0 fires in frame 2 · For bug.blif, two high samples of en make both registers high. Frame 0 is the initial state. Po identifies the failing output.](../figures/print_status.svg)

## When to use

Run it after `sat`, `bmc` or `pdr` to find out whether the solver found a counterexample.

## Quick start

```abc
read examples/flows/bug.blif
strash
bmc -F 4
print_status
```

Example output

```text
Output 0 of miter "pipeline" was asserted in frame 2. Time =     0.01 sec
Status = 0  Frames = 2   CEX: Po =   0  Frame =   2  FF = 2  PI = 1  Bit =       5  1s =       2 (66.67 %)
```

## How it works

Here `Output 0` fires in `frame 2`. With frame zero as the initial state, two state updates have elapsed.

A verification status belongs to a particular design, output and solver run. Scripts can use it to choose the next action.

## Options

```text
print_status [-L file] [-osh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-L file` | the log file name | no logging |
| `-o` | toggle printing output status | no |
| `-s` | toggle using short print-out | yes |
| `-h` | print the command usage | — |

## Pitfalls

Avoid stale results after loading or solving another design. Handle open, proved and refuted outcomes separately.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L120) · [`Abc_CommandPrintStatus`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1720)

Symbols in the handler · [`Abc_NtkDumpOneCexSpecial`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1722) · [`Abc_NtkPrintPoEquivs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1723) · [`Abc_CexPrintStats`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1771) · [`Abc_ObjName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1815) · [`Abc_NtkPo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1815)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`write_cex`](write_cex.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
