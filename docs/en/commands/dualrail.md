# `dualrail`

[简体中文](../../zh/commands/dualrail.md)

Encode logic values on two rails and construct a miter that can detect an unknown X at the outputs.

![Two registers → Encode each on two rails → Four bits to track X · Two wires encode each original bit so that a simulated value can also be unknown. Two original registers therefore need four encoded bits.](../figures/dualrail.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
dualrail
print_stats
```

Example output

```text
pipeline                      : i/o =    1/    1  lat =    4  and =      7  lev =  3
```

## How it works

Two registers become four because each state bit uses two rails. The default target is unknown, while `-z` and `-o` test for 0 and 1 respectively.

Register outputs supply the present state and their inputs define the next state. Identical combinational logic can produce different traces under different reset values.

## Options

```text
dualrail [-I num] [-txfczovh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-I num` | the number of first PIs interpreted as ternary | 0 |
| `-t` | toggle ternary flop init values for all flops | const0 init values |
| `-x` | toggle ternary flop init values for DC-valued flops | const0 init values |
| `-f` | toggle mitering flops instead of POs | POs |
| `-c` | toggle complementing the miter output | no |
| `-z` | toggle checking PO==0 instead of PO==X | no |
| `-o` | toggle checking PO==1 instead of PO==X | no |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Separate ports from register boundaries. Track state correspondence and check changes under sequential semantics.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L94) · [`Abc_CommandDualRail`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L994)

Symbols in the handler · [`Abc_NtkFindDcLatches`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L996) · [`Abc_NtkToDar`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1071) · [`Saig_ManDupDual`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1072) · [`Aig_ManStop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1073) · [`Abc_NtkFromAigPhase`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1074)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
