# `read_status`

[简体中文](../../zh/commands/read_status.md)

Read solver status from a verification log produced by write_status to transfer a result between sessions.

![Log from write_status → Recover verification data → Session solver status](../figures/read_status.svg)

## When to use

Before running the example · [`read_truth`](read_truth.md) → [`strash`](strash.md) → [`sat`](sat.md) → [`write_status`](write_status.md)

## Quick start

```abc
read_truth 8
strash
sat
write_status state.log
read_status state.log
print_status
```

Output files · `state.log`

Example output

```text
SATISFIABLE    Time =     0.00 sec
Status = 0  Frames = -1   CEX: Po =  -1  Frame =  -1  FF = 0  PI = 0  Bit =       0  1s =       0 (  nan %)
```

## How it works

This restores a SAT status from a log. Check the associated target and frame count before replaying a witness.

A verification status belongs to a particular design, output and solver run. Scripts can use it to choose the next action.

## Options

```text
read_status [-h] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | prints the command summary | — |

## Pitfalls

Avoid stale results after loading or solving another design. Handle open, proved and refuted outcomes separately.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L140) · [`IoCommandReadStatus`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1717)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`write_cex`](write_cex.md) · [`read_truth`](read_truth.md) · [`strash`](strash.md) · [`sat`](sat.md) · [`write_status`](write_status.md) · [Glossary](../glossary.md)
