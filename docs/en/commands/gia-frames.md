# `&frames`

[简体中文](../../zh/commands/gia-frames.md)

Unroll consecutive frames into combinational logic. Register initialization controls the states allowed in the first frame.

![Initial register values → Link consecutive frames → Combinational expansion · Each state input in the next frame takes the preceding frame’s register input. The example exposes one input and one output per frame.](../figures/gia-frames.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
&get
&frames -F 3 -i
&ps
```

Example output

```text
pipeline : i/o =      3/      3  and =       0  lev =    0 (   0.00)  mem = 0.00 MB
```

## How it works

The example’s `i/o = 3/3` gives one input and output per frame of the unrolled graph. To locate a frame that can assert `bad`, run `&bmc` on the original sequential graph.

Register outputs supply the present state and their inputs define the next state. Identical combinational logic can produce different traces under different reset values.

## Options

```text
&frames [-FL <num>] [-soibavh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F num` | the number of frames to unroll | 32 |
| `-L num` | the limit on fanout count of resets/enables to cofactor | 0 |
| `-s` | toggle disabling structural hashing | no |
| `-o` | toggle ORing corresponding POs | no |
| `-i` | toggle initializing registers | no |
| `-b` | toggle computing special AIG for BMC | no |
| `-a` | toggle using new algorithm | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Separate ports from register boundaries. Track state correspondence and check changes under sequential semantics.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L130) · [`Abc_CommandAbc9Frames`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3584)

Symbols in the handler · [`Gia_ManFrames2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3586) · [`Gia_ManFraSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3594) · [`Gia_ManFramesInitSpecial`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3657) · [`Gia_ManUnrollAndCofactor`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3659) · [`Gia_ManFrames`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3663)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
