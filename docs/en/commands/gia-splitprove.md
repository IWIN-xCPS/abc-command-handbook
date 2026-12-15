# `&splitprove`

[简体中文](../../zh/commands/gia-splitprove.md)

Split a combinational proof into cases. One counterexample refutes equivalence. A proof must cover all cases.

![Equivalence question → Prove each case separately → One failure refutes equality](../figures/gia-splitprove.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read examples/lab/and2.blif
strash
&get
&splitprove -P 1
```

## How it works

Splitting a signal into zero and one covers the original space. Both branches must pass to prove the whole goal.

Combinational equivalence checking encodes differences between paired outputs. An assignment that activates a difference is a counterexample.

## Options

```text
&splitprove [-PTIL num] [-svwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-P num` | the number of concurrent processes | 1 |
| `-T num` | runtime limit in seconds per subproblem | 10 |
| `-I num` | the max number of iterations (0 = infinity) | 0 |
| `-L num` | maximum look-ahead during cofactoring | 1 |
| `-s` | enable silent computation (no reporting) | no |
| `-v` | toggle printing verbose information | no |
| `-w` | toggle printing more verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the port correspondence. Hitting a resource limit leaves the question open.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L129) · [`Abc_CommandAbc9SplitProve`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3761)

Symbols in the handler · [`Cec_GiaSplitTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3763)

[`cec`](cec.md) · [`miter`](miter.md) · [`sat`](sat.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
