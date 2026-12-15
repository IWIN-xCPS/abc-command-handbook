# `&era`

[简体中文](../../zh/commands/gia-era.md)

Enumerate reachable states in a small sequential graph. Stop on an asserted miter output or cap the number of states.

![Initial states → Enumerate successors → Test for bad outputs](../figures/gia-era.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
&get
&era -S 64 -m
```

Example output

```text
States =         3. Reached =         5. R = 0.600. Depth =     3. Mem =    12.02 MB.  Time =     0.01 sec
Stopped after finding 5 state cubes (1 not contained) with depth 2.  Time =     0.01 sec
Output 3 of miter "pipeline" was asserted in frame 2.
The number of unique state minterms in computed state cubes is 4.   Time =     0.00 sec
Generated counter-example verified correctly.
```

## How it works

The example asserts the output in frame 2, counting from frame 0. The final `Generated counter-example verified correctly` confirms that replay reproduced the failure.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
&era [-S num] [-mcdvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-S num` | the max number of states (num > 0) | 1000000000 |
| `-m` | stop when the miter output is 1 | no |
| `-c` | use state cubes instead of state minterms | yes |
| `-d` | toggle dumping STG into a file | no |
| `-v` | print verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L118) · [`Abc_CommandAbc9Era`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2833)

Symbols in the handler · [`Gia_ManCollectReachable`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2841) · [`Gia_ManArePerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2842)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
