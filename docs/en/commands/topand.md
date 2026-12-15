# `topand`

[简体中文](../../zh/commands/topand.md)

Split a single-output combinational miter along its top AND structure. The output must have an uncomplemented AND driver.

![A positive AND root → Expose both fanins → Two separate outputs · To satisfy the original target, a single assignment must make both outputs high. Solving each output separately can choose incompatible inputs.](../figures/topand.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/lab/and2.blif
strash
topand
print_stats
```

Example output

```text
and2                          : i/o =    2/    2  lat =    0  and =      0  lev =  0
```

## How it works

Splitting `a ∧ b` exposes `a` and `b` as two outputs, giving `and = 0`. Both outputs must be high under the same assignment to satisfy the original target.

A typical combinational miter compares paired outputs and ORs their differences. Any assignment activating that signal distinguishes the two designs.

## Options

```text
topand [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

Check name and position matching. Implication rules out differences in only one direction. Equivalence requires both.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L133) · [`Abc_CommandTopAnd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2040)

Symbols in the handler · [`Abc_NtkTopAnd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2044) · [`Abc_ObjFaninC0`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2082) · [`Abc_NtkPo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2082) · [`Abc_ObjIsNode`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2087) · [`Abc_ObjChild0`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2087)

[`miter`](miter.md) · [`cec`](cec.md) · [`sat`](sat.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
