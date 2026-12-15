# `dframes`

[简体中文](../../zh/commands/dframes.md)

Unroll and simplify sequential logic with a chosen prefix length. Use `-i` to initialize the first frame from the design.

![Initial state with -i → Unroll with prefix frames → Simplified frame logic](../figures/dframes.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
dframes -N 1 -F 3 -i
print_stats
```

Example output

```text
Mapped =     0.00 sec
Normal =     0.00 sec
pipeline                      : i/o =    3/    3  lat =    0  and =      1  lev =  1
```

## How it works

The request specifies three frames with one prefix frame. The resulting `i/o = 3/3` shows that the prefix is included in the total.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
dframes [-NF <num>] [-ivh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N num` | the number of frames to use as prefix | 5 |
| `-F num` | the number of frames to unroll | 5 |
| `-i` | toggles initializing the first frame | no |
| `-v` | toggles outputting verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L104) · [`Abc_CommandDFrames`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L304)

Symbols in the handler · [`Abc_NtkDarFrames`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L313) · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L375)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
