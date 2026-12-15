# `frames`

[简体中文](../../zh/commands/frames.md)

Unroll multiple register transitions into combinational logic. Use `-i` to fix the initial state for post-reset analysis.

![Copy the transition logic → Start at zero with -i → Read three frame outputs · Each frame gets a fresh en. In frame 2, q holds en₁ and r holds en₀, so bad first becomes possible after two updates.](../figures/frames.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
frames -F 3 -i
print_stats
```

Example output

```text
pipeline_3_frames             : i/o =    3/    3  lat =    0  and =      1  lev =  1
```

## How it works

Each of three frames has its own `en`. The first two outputs are constant 0 and the third ANDs the first two samples, leaving one AND node.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
frames [-F <num>] [-ivh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F <num>` | the number of frames to unroll | 5 |
| `-i` | toggles initializing the first frame | no |
| `-v` | toggles outputting verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L103) · [`Abc_CommandFrames`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L217)

Symbols in the handler · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L268) · [`Abc_NtkFrames`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L269)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
