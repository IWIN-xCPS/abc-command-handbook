# `testnpn`

[简体中文](../../zh/commands/testnpn.md)

Test canonical or semi-canonical NPN forms. Cofactor one-counts offer a quick screening alternative to exhaustive enumeration.

![Truth tables → Group by NPN forms → Count function classes · Permuting or inverting inputs and optionally inverting the output can map several truth tables to one representative.](../figures/testnpn.svg)

## When to use

Before running the example · [`testrand`](testrand.md)

## Quick start

```abc
testrand -N 6 -F 8 tables.txt
testnpn -A 2 tables.txt
```

Output files · `tables.txt`

Example output

```text
Generated 8 random 6-variable functions and dumped them into file "tables.txt".
Applying counting 1s          to        8 funcs of  6 vars...  Classes =        8  Time =     0.00 sec
```

## How it works

`-A 2` groups functions by a semi-canonical form based on cofactor one-counts and reports `Classes = 8` here. Cross-check with `-A 1` for exact NPN classification.

A truth table stores one output bit per input assignment. Each additional variable doubles its length.

## Options

```text
testnpn [-AN <num>] [-dbvh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-A <num>` | semi-caninical form computation algorithm | 0 |
| `-N <num>` | the number of support variables (binary files only) | unused |
| `-d` | toggle dumping resulting functions into a file | no |
| `-b` | toggle dumping in binary format | no |
| `-v` | toggle verbose printout | no |
| `-h` | print the command usage | — |

## Pitfalls

Check bit order with a two-input AND. Permuting or complementing inputs or complementing the output changes the encoding.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L128) · [`Abc_CommandTestNpn`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1800)

Symbols in the handler · [`Abc_NpnTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1802)

[`read_truth`](read_truth.md) · [`print_dsd`](print_dsd.md) · [`print_io`](print_io.md) · [`testrand`](testrand.md) · [Glossary](../glossary.md)
