# `bm2`

[简体中文](../../zh/commands/bm2.md)

Look for input and output permutations that align two networks. First check that the respective port counts agree.

![Compare port counts → Search I/O permutations → Corresponding port pairs](../figures/bm2.svg)

## When to use

Try it when two netlists have different port orders and the correspondence is unknown.

## Quick start

```abc
bm2 examples/flows/and.blif examples/flows/and.blif
```

Output files · `hadi.txt`

Example output

```text
Primary input #0 is different in network 1 ( "N1:a") and in network 2 ("N2:pi0").
Abc_NtkAppend(): The union of the network PIs is computed (warning).
Warning: Procedure Abc_NtkAppend() added 2 new CIs.
…
*** Networks are equivalent ***
Runtime =     0.00 sec
```

## How it works

The identifiers `N2:pi0` and `N1:a` belong to the second and first networks. Read the reported pairs as correspondences before checking the verdict.

Combinational equivalence checking encodes differences between paired outputs. An assignment that activates a difference is a counterexample.

## Options

```text
bm2 <file1> <file2>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

Check the port correspondence. Hitting a resource limit leaves the question open.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L115) · [`Abc_CommandBm2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1698)

Symbols in the handler · [`Abc_NtkPrepareTwoNtks`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1729) · [`Abc_NtkPermute`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1742) · [`Abc_NtkShortNames`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1743) · [`Abc_ObjNamePrefix`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1746) · [`Nm_ManDeleteIdName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1747)

[`cec`](cec.md) · [`miter`](miter.md) · [`sat`](sat.md) · [Glossary](../glossary.md)
