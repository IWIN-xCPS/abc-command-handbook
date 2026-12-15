# `testdec`

[简体中文](../../zh/commands/testdec.md)

Benchmark Boolean decomposition algorithms on the same truth tables. `-A 1` algebraically factors an irredundant SOP.

![Same truth tables → Compare decompositions → Total AIG node counts](../figures/testdec.svg)

## When to use

Before running the example · [`testrand`](testrand.md)

## Quick start

```abc
testrand -N 6 -F 8 tables.txt
testdec -A 1 -v tables.txt
```

Output files · `tables.txt`

Example output

```text
Generated 8 random 6-variable functions and dumped them into file "tables.txt".
Using truth tables from file "tables.txt"...
Applying factoring  to        8 funcs of  6 vars...
…
      7 :      F = ((!a + ((d + ((!b + ((c + e)(!e + !f)))(b + (c # f))))(b + ((c + (!d + !e))(!c + (e + !f))))))((a + ((!b + ((!c + (!d + !f))(c + (!e + f))))((b + (((c + d) + (!e + !f…
AIG nodes =      310  Time =     0.04 sec
```

## How it works

The example reports `AIG nodes = 310` over eight functions. Reuse the same `tables.txt` when comparing algorithms to keep differences in the sample set out of the comparison.

A truth table stores one output bit per input assignment. Each additional variable doubles its length.

## Options

```text
testdec [-AN <num>] [-vh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-A <num>` | decomposition algorithm | 0 |
| `-N <num>` | the number of support variables (binary files only) | unused |
| `-v` | toggle verbose printout | no |
| `-h` | print the command usage | — |

## Pitfalls

Check bit order with a two-input AND. Permuting or complementing inputs or complementing the output changes the encoding.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L127) · [`Abc_CommandTestDec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1707)

Symbols in the handler · [`Abc_DecTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1709)

[`read_truth`](read_truth.md) · [`print_dsd`](print_dsd.md) · [`print_io`](print_io.md) · [`testrand`](testrand.md) · [Glossary](../glossary.md)
