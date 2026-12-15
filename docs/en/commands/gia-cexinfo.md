# `&cexinfo`

[简体中文](../../zh/commands/gia-cexinfo.md)

Analyze a stored witness against the current GIA. Find a failing trace first and keep the circuit unchanged.

![Saved counterexample → Trace on the same GIA → Inspect failing behavior](../figures/gia-cexinfo.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&bmc`](gia-bmc.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
&get
&bmc -F 5
&cexinfo
```

Example output

```text
Output 0 of miter "pipeline" was asserted in frame 2.  Time =     0.00 sec
Inner states: CEX: Po =   0  Fr =   2  FF = 0  PI = 3  Bit =      9  1 =       5 (55.56 %) 1pi =       2 (66.67 %) 1ppi =       3 (50.00 %)
Implications: CEX: Po =   0  Fr =   2  FF = 0  PI = 3  Bit =      9  1 =       3 (33.33 %) 1pi =       0 ( 0.00 %) 1ppi =       3 (50.00 %)
…
Minimized:    CEX: Po =   0  Fr =   2  FF = 0  PI = 3  Bit =      9  1 =       5 (55.56 %) 1pi =       2 (66.67 %) 1ppi =       3 (50.00 %)
Time =     0.00 sec
```

## How it works

Use `Po` and `Fr` to locate the failing output and frame. Compare `Care bits` with `Minimized` to assess how many bits still need fixing.

A counterexample records an initial state and an input sequence. Replay should activate the reported output at the indicated frame.

## Options

```text
&cexinfo [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-d` | **No effect.** Does not enable dual-output mode. | — |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Restore the input and register correspondence after reordering. Trace format, bit order and frame numbering matter.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L119) · [`Abc_CommandAbc9CexInfo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2923)

Symbols in the handler · [`Bmc_CexTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2925)

[`write_cex`](write_cex.md) · [`read_cex`](read_cex.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [`&bmc`](gia-bmc.md) · [Glossary](../glossary.md)
