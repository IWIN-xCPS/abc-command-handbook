# `cexcut`

[简体中文](../../zh/commands/cexcut.md)

Extract bad-state logic from selected frames of the current counterexample and install a new network for analysis.

![Failure trace in bug.blif → Select frames 0 through 2 → Derive bad-state logic · The interval includes both endpoints. The result is a network describing bad states, so inspect its logic with print_stats.](../figures/cexcut.svg)

## When to use

The example starts with a bounded search for a counterexample.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`bmc`](bmc.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
bmc -F 3
cexcut -F 0 -G 2
print_stats
```

Example output

```text
Output 0 of miter "pipeline" was asserted in frame 2. Time =     0.01 sec
pipeline                      : i/o =    1/    1  lat =    2  and =      1  lev =  1
```

## How it works

The interval `-F 0 -G 2` covers reset through failure. The resulting network has two registers here. Consider `-c` for a combinational condition.

A counterexample records an initial state and an input sequence. Replay should activate the reported output at the indicated frame.

## Options

```text
cexcut [-FG num] [-cnmvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F num` | 0-based number of the starting frame | 0 |
| `-G num` | 0-based number of the ending frame | 1000000000 |
| `-c` | toggle outputting unate combinational circuit | no |
| `-n` | toggle generating only one bad state | no |
| `-m` | toggle generating bad states for all frames after G | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Restore the input and register correspondence after reordering. Trace format, bit order and frame numbering matter.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L100) · [`Abc_CommandCexCut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L930)

Symbols in the handler · [`Abc_NtkToDar`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1005) · [`Bmc_AigTargetStates`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1006) · [`Aig_ManStop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1007) · [`Abc_NtkFromAigPhase`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1013)

[`write_cex`](write_cex.md) · [`read_cex`](read_cex.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [`bmc`](bmc.md) · [Glossary](../glossary.md)
