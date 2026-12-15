# `funenum`

[简体中文](../../zh/commands/funenum.md)

Enumerate minimum two-input-gate implementations of small functions under support and gate limits to study coverage by size.

![Input and support limits → Enumerate two-input gates → Coverage by minimum size](../figures/funenum.svg)

## When to use

Explore which small functions fit within a given gate budget.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
funenum -I 3 -S 3 -M 3
```

## How it works

The target uses `-I` inputs. The intermediate support limit `-S` must be at least `-I` and at most 6.

Exact synthesis constrains node types, connections and target functions to find an implementation within a size bound.

## Options

```text
funenum [-SIM num] [-trldmvph]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-S num` | the maximum intermediate support size | 4 |
| `-I num` | the number of inputs of Boolean functions | 4 |
| `-M num` | the maximum number of 2-input gates | 32 |
| `-t` | toggle adding combination of two gates | no |
| `-r` | toggle reducing the last level | no |
| `-l` | toggle generating L(f) rather than C(f) | no |
| `-d` | toggle generating D(f) rather than C(f) | no |
| `-m` | toggle generating multiplicity statistics | no |
| `-p` | toggle dumping result library (formula and AIG) | no |
| `-v` | toggle verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Optimality requires excluding all smaller sizes in the same model. A timeout or a change of gate basis affects the conclusion.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L83) · [`Abc_CommandFunEnum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1505)

Symbols in the handler · [`Dtt_EnumerateLf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1507) · [`Dau_FunctionEnum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1508) · [`Dau_ConstructAigFromFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1509) · [`Gia_DumpAiger`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1592)

[`read_truth`](read_truth.md) · [`sat`](sat.md) · [`cec`](cec.md) · [Glossary](../glossary.md)
