# `print_supp`

[简体中文](../../zh/commands/print_supp.md)

Inspect the inputs supporting each combinational output. Distinguish reachability in the graph from functional dependence.

![Start at each output → Trace paths to inputs → Count distinct inputs · Structural support counts each reachable input once. Even though ab feeds both branches of mux, a and b each count only once.](../figures/print_supp.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

Aliases and shortcuts · `psu`

## Quick start

```abc
read examples/pilot.blif
strash
print_supp
```

Example output

```text
Structural support info:
    0                 match :  Cone =     7.  Supp =     8. (PIs =     8. FFs =     0.)
    1                   mux :  Cone =     8.  Supp =     7. (PIs =     7. FFs =     0.)
    2                parity :  Cone =     6.  Supp =     3. (PIs =     3. FFs =     0.)
```

## How it works

Structural support asks whether a path exists. Functional support also asks whether flipping that input can change the output.

Fanin traversal finds structural support. A variable affects the function only if its two cofactors differ on some assignment.

## Options

```text
print_supp [-svwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-s` | toggle printing structural support only | yes |
| `-v` | enable verbose output | no |
| `-w` | enable printing CI/CO dependency matrix | no |
| `-h` | print the command usage | — |

## Pitfalls

Restructuring can change the reachable nodes. Check input order before interpreting support indices.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L104) · [`Abc_CommandPrintSupport`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L798)

Symbols in the handler · [`Sim_ComputeFunSupp`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L806) · [`Abc_NtkPrintStrSupports`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L807)

[`print_io`](print_io.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
