# `majexact`

[简体中文](../../zh/commands/majexact.md)

Build an odd-input majority function from a chosen number of three-input majority gates.

![Inputs 0, 1, 1 → Count two high inputs → MAJ returns 1 · A three-input majority gate returns 1 when at least two inputs are high. Exact synthesis must match this rule across all eight rows.](../figures/majexact.svg)

## When to use

Set input count and gate count separately.

## Quick start

```abc
majexact -I 3 -N 1
```

Example output

```text
The number of parameter variables = 4.
        Node  5
 0 :   .   .   .
…
03 = MAJ( a b c )
Total runtime =     0.00 sec
```

## How it works

The line `03 = MAJ( a b c )` shows one gate suffices. Input `011` has two high bits, giving output 1.

Exact synthesis constrains node types, connections and target functions to find an implementation within a size bound.

## Options

```text
majexact [-INR <num>] [-fcrgvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-I <num>` | the number of input variables | 3 |
| `-N <num>` | the number of MAJ3 nodes | 1 |
| `-R <num>` | the number of additional connections | 0 |
| `-f` | toggle using constant fanins | no |
| `-c` | toggle using cascade topology | no |
| `-r` | toggle using random topology | no |
| `-g` | toggle using Glucose 3.0 by Gilles Audemard and Laurent Simon | no |
| `-v` | toggle verbose printout | yes |
| `-h` | print the command usage | — |

## Pitfalls

Optimality requires excluding all smaller sizes in the same model. A timeout or a change of gate basis affects the conclusion.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L68) · [`Abc_CommandMajExact`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L461)

Symbols in the handler · [`Maj_ManExactSynthesis`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L463) · [`Maj_ManExactSynthesis2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L464)

[`read_truth`](read_truth.md) · [`sat`](sat.md) · [`cec`](cec.md) · [Glossary](../glossary.md)
