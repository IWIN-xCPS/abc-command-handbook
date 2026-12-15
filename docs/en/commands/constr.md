# `constr`

[简体中文](../../zh/commands/constr.md)

Manage verification constraints. Before tagging the last outputs with `-N`, check output order and active polarity.

![Three outputs → Tag the last with -N 1 → Two targets, one constraint](../figures/constr.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/pilot.blif
strash
constr -N 1
print_stats
```

Example output

```text
Warning: The network is combinational.
Setting the last 1 POs as constraint outputs.
pilot                         : i/o =   10/    3(c=1)  lat =    0  and =     20  lev =  7
```

## How it works

The notation `3(c=1)` means one of three outputs is a constraint and two remain ordinary outputs. Tagging adds no new output.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
constr [-FCPN num] [-rpisavh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F num` | the max number of timeframes to consider | 1 |
| `-C num` | the max number of conflicts in SAT solving | 1000 |
| `-P num` | the max number of propagations in SAT solving | 1000 |
| `-N num` | manually set the last &lt;num> POs to be constraints | -1 |
| `-r` | manually remove the constraints, converting them to POs | no |
| `-p` | remove constraints instead of converting them to POs | no |
| `-s` | toggle using structural detection methods | no |
| `-i` | toggle inverting already defined constraints | no |
| `-a` | toggle fast implication detection | yes |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L86) · [`Abc_CommandConstr`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L429)

Symbols in the handler · [`Abc_NtkDarConstr`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L444) · [`Abc_NtkMakeOnePo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L445) · [`Abc_NtkConstrNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L544) · [`Abc_NtkDarConstrProfile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L587) · [`Abc_NtkInvertConstraints`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L590)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
