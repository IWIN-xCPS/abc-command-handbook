# `read_cex`

[简体中文](../../zh/commands/read_cex.md)

Load a witness against the current design, using write_cex -a to produce the expected format. Omitting -a fails on this example.

![Load a saved trace → Replay register updates → Confirm the failing frame · A witness assigns initial state bits and primary inputs over time. Preserve input and register order when replaying bug.blif.](../figures/read_cex.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`bmc`](bmc.md) → [`write_cex`](write_cex.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
bmc -F 4
write_cex -a witness.cex
read_cex witness.cex
print_status
```

Output files · `witness.cex`

Example output

```text
Output 0 of miter "pipeline" was asserted in frame 2. Time =     0.01 sec
Counter-example verification succeeded.
Status = 1  Frames = 2   CEX: Po =   0  Frame =   2  FF = 2  PI = 1  Bit =       5  1s =       2 (66.67 %)
```

## How it works

With register and input order preserved, replay confirms that output zero is high in frame two.

A counterexample records an initial state and an input sequence. Replay should activate the reported output at the indicated frame.

## Options

```text
read_cex [-ch] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-c` | toggle check after reading | yes |
| `-x` | read x bits for verification | no |
| `-h` | prints the command summary | — |

## Pitfalls

Restore the input and register correspondence after reordering. Trace format, bit order and frame numbering matter.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L129) · [`IoCommandReadCex`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L948)

Symbols in the handler · [`Abc_NtkToDar`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1002) · [`Bmc_CexCareVerify`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1005) · [`Bmc_CexCareVerifyAnyPo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1009) · [`Aig_ManStop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1010) · [`Abc_CexFreeP`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1013)

[`write_cex`](write_cex.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [`bmc`](bmc.md) · [Glossary](../glossary.md)
