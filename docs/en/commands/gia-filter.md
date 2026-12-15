# `&filter`

[简体中文](../../zh/commands/gia-filter.md)

Filter existing equivalence classes by partition membership.

![Two candidate classes → Keep only registers → Or keep register classes · Q₁ and Q₂ are registers. With -f only registers survive. With -g a class with a register survives intact.](../figures/gia-filter.svg)

## When to use

With two parts, discard classes confined to one side.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
&filter part-a.txt part-b.txt
```

## How it works

`-f` drops nonregister members while `-g` drops entire classes containing no registers. Choose one because specifying both skips this filter.

Structural choices retain functionally equivalent subgraphs in an equivalence class. A choice-aware mapper can explore several implementations.

## Options

```text
&filter [-fgivh] <PartA_FileName> <PartB_FileName>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-f` | toggle removing all elements except flops | no |
| `-g` | toggle removing classes without flops | no |
| `-i` | toggle using flop inputs instead of flop outputs | no |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Alternatives add graph nodes. Compare final area and depth under identical settings and check that intermediate passes preserve choices.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L134) · [`Abc_CommandAbc9Filter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3471)

Symbols in the handler · [`Abc_CommandAbc9Srm2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3501) · [`Gia_ManFilterEquivsUsingLatches`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3516) · [`Gia_ManFilterEquivsUsingParts`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3522)

[`dch`](dch.md) · [`&dch`](gia-dch.md) · [`if`](if.md) · [Glossary](../glossary.md)
