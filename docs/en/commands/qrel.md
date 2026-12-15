# `qrel`

[简体中文](../../zh/commands/qrel.md)

Convert a sequential network into a combinational relation of allowed state transitions. Primary inputs are quantified out by default.

![Current state and inputs → Quantify out inputs → Relation R(state, next)](../figures/qrel.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/flows/safe.blif
strash
qrel
print_stats
```

Example output

```text
interlock                     : i/o =    4/    1  lat =    0  and =      7  lev =  4
```

## How it works

Present and next values of the two state bits account for four inputs. A true output means some value of `en` permits the transition.

Register outputs supply the present state and their inputs define the next state. Identical combinational logic can produce different traces under different reset values.

## Options

```text
qrel [-qvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-I num` | Source · Set the variable index `iVar` | — |
| `-q` | perform quantification of inputs | yes |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Separate ports from register boundaries. Track state correspondence and check changes under sequential semantics.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L145) · [`Abc_CommandQuaRel`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3165)

Symbols in the handler · [`Abc_NtkTransRel`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3169) · [`Abc_NtkGetChoiceNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3209) · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3223)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
