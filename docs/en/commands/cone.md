# `cone`

[简体中文](../../zh/commands/cone.md)

Keep the logic needed to drive a selected signal. Extract an output’s fanin cone to isolate its behavior.

![Choose output match → Trace its eight inputs → Keep only this output cone · The path to match uses a through h. Removing the mux and parity cones drops k and sel because neither feeds match.](../figures/cone.svg)

## When to use

Before running the example · [`read`](read.md)

## Quick start

```abc
read examples/pilot.blif
cone match
print_stats
```

Example output

```text
pilot_match                   : i/o =    8/    1  lat =    0  nd =     7  edge =     14  cube =     7  lev = 7
```

## How it works

Only `a` through `h` affect `match`. Extraction drops the input count from ten to eight by removing `sel` and the parity input `k`.

A logic node can have several fanins and a local Boolean function. In sum-of-products form each product term corresponds to a cube.

## Options

```text
cone [-ORN num] [-amh] <name>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-O num` | (optional) the 0-based number of the CO to extract | — |
| `-R num` | (optional) the number of outputs to extract | — |
| `-N <list>` | (optional) a comma-separated list of zero-based primary output indexes | — |
| `-m` | toggle keeping only MFFC or complete TFI cone | TFI cone |
| `-a` | toggle keeping all CIs or structral support only | structural |
| `-h` | print the command usage | — |

## Pitfalls

Check the function representation. Conversion to SOP can produce many cubes even with a modest number of inputs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L127) · [`Abc_CommandCone`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1482)

Symbols in the handler · [`Abc_NtkSelectPos`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1493) · [`Abc_NtkFindNode`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1573) · [`Nm_ManFindIdByName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1579) · [`Abc_NtkObj`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1583) · [`Abc_NtkCreateMffc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1585)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [Glossary](../glossary.md)
