# `&lneteval`

[简体中文](../../zh/commands/gia-lneteval.md)

Compute classification accuracy from saved simulation outputs, the current GIA output count and a group width. The higher group index wins a tie.

![Saved output vectors → Score output groups → Classification accuracy](../figures/gia-lneteval.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read examples/pilot.blif
strash
&get
&lneteval -O 1 outputs.bin labels.txt
```

## How it works

Use the binary outputs from `&lnetsim` first and one decimal class label per line second. Each bit group encodes a score, and a sample counts as correct when the highest-scoring group index matches its label.

Simulation propagates patterns through the logic and samples outputs. Bit-parallel simulation processes several patterns in a machine word.

## Options

```text
&lneteval [-O num] [-vh] <file> <file2>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-O num` | the output group size | -1 |
| `-v` | toggles verbose output | no |
| `-h` | prints the command usage | — |

## Pitfalls

Record pattern count, seed and frame count. A finite sample with no discrepancy still calls for formal checking.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L117) · [`Abc_CommandAbc9LNetEval`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2772)

Symbols in the handler · [`Gia_ManSimInfoEval`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2774)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
