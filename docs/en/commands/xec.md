# `xec`

[简体中文](../../zh/commands/xec.md)

Check combinational equivalence with unknown X values.

![Networks with X values → Validate SAT witness → Reject spurious mismatch](../figures/xec.svg)

## When to use

Align input and output interfaces before comparing the specification and implementation.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
xec spec.v impl.v
```

## How it works

When a SAT model needs validation, the checker tests whether it is a valid X-aware counterexample. A failed validation yields `UNDECIDED` and leaves inequivalence unestablished.

Combinational equivalence checking encodes differences between paired outputs. An assignment that activates a difference is a counterexample.

## Options

```text
xec [-cfvh] <file1> <file2>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-c` | toggle using CaDiCaL SAT-only solving | no |
| `-f` | toggle using experimental feature | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the port correspondence. Hitting a resource limit leaves the question open.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L102) · [`Abc_CommandRunTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L251)

Symbols in the handler · [`Acb_NtkRunTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L253)

[`cec`](cec.md) · [`miter`](miter.md) · [`sat`](sat.md) · [Glossary](../glossary.md)
