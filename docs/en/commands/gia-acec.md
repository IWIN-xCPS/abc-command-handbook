# `&acec`

[简体中文](../../zh/commands/gia-acec.md)

Check combinational equivalence of arithmetic circuits. With one filename, the current GIA supplies the other side.

![Two arithmetic cones → Match adder trees → Check paired outputs](../figures/gia-acec.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&write`](gia-write.md)

## Quick start

```abc
read examples/lab/adder8.blif
strash
&get
&write adder.aig
&acec adder.aig
```

Output files · `adder.aig`

Example output

```text
The adder tree has 14 internal cut points. There is no internal fanouts.
The adder tree has 14 internal cut points. There is no internal fanouts.
Finished computing equivalent nodes.  Time =     0.00 sec
…
Matching of adder trees in LHS and RHS succeeded.  Time =     0.00 sec
Networks are equivalent.  Time =     0.01 sec
```

## How it works

The example compares an adder with its own export. After adder trees match, look for the final `Networks are equivalent` verdict.

Combinational equivalence checking encodes differences between paired outputs. An assignment that activates a difference is a counterexample.

## Options

```text
&acec [-CT num] [-mdtbvh] <file1> <file2>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-C num` | the max number of conflicts at a node | 1000 |
| `-T num` | approximate runtime limit in seconds | 0 |
| `-m` | toggle miter vs. two circuits | two circuits |
| `-d` | toggle using dual output miter | no |
| `-t` | toggle using two-word miter | no |
| `-b` | toggle working with Booth multipliers | no |
| `-v` | toggle verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the port correspondence. Hitting a resource limit leaves the question open.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L131) · [`Abc_CommandAbc9Acec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3970)

Symbols in the handler · [`Acec_ManCecSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3976) · [`Gia_ManDemiterDual`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4047) · [`Acec_Solve`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4048) · [`Gia_ManDemiterTwoWords`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4059) · [`Gia_ManDemiterToDual`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4066)

[`cec`](cec.md) · [`miter`](miter.md) · [`sat`](sat.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [`&write`](gia-write.md) · [Glossary](../glossary.md)
