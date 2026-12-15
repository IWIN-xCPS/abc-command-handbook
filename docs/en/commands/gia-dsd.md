# `&dsd`

[简体中文](../../zh/commands/gia-dsd.md)

Collapse logic by disjoint-support decomposition, separating subfunctions that depend on disjoint input sets.

![Two products joined by OR → Separate variable sets → Compute each independently · Neither product uses an input from the other. Replacing c by a breaks this particular disjoint split.](../figures/gia-dsd.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&dsd
&ps
```

Example output

```text
pilot    : i/o =     10/      3  and =      21  lev =    7 (   5.00)  mem = 0.00 MB
```

## How it works

The two terms of `(a ∧ b) ∨ (c ∧ d)` have disjoint input sets and can be decomposed separately. Replacing `c` with `a` breaks that property for this grouping.

Disjoint-support decomposition seeks subfunctions over non-overlapping input sets. A component that cannot be decomposed further may remain intact.

## Options

```text
&dsd [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-l` | **No effect.** Does not control level updates. | — |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check support and variable order. Different structures can implement the same function.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L157) · [`Abc_CommandAbc9Dsd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4087)

Symbols in the handler · [`Gia_ManCollapseTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4089)

[`print_dsd`](print_dsd.md) · [`read_truth`](read_truth.md) · [`strash`](strash.md) · [`read`](read.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
