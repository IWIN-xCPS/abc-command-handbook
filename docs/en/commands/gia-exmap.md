# `&exmap`

[简体中文](../../zh/commands/gia-exmap.md)

Search with SAT for an implementation of a hexadecimal truth table with up to six variables.

![Decode hex 6 → Target XOR → Search at N = 3 · The middle two rows of the truth table are 1, so the target is XOR. The search asks for three nodes and needs an external solver.](../figures/gia-exmap.svg)

## When to use

Specify a node count and make the external `kadical` solver available.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
&exmap -N 3 -T 2 6
```

## How it works

One hex digit encodes four truth-table rows. Here `6` is binary `0110`, the two-input XOR, and `-N 3` requests a three-node implementation of it. If `kadical.exe` cannot start, the command can still print `no solution or reached a resource limit`. Check the external solver diagnostic first.

Exact synthesis constrains node types, connections and target functions to find an implementation within a size bound.

## Options

```text
&exmap [-NBRCT num] [-S str] [-mfvh] <truth>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N num` | the number of nodes | 0 |
| `-B num` | the bound on the solution size | 0 |
| `-R num` | random number generator seed | 0 |
| `-C num` | the conflict limit | 0 |
| `-T num` | runtime limit in seconds | 0 |
| `-S str` | structural guidance from the user | unknown |
| `-m` | toggles using multi-level primitives | no |
| `-f` | toggles keeping the intermediate CNF file | no |
| `-v` | toggles verbose output | no |
| `-h` | prints the command usage | — |

## Pitfalls

Optimality requires excluding all smaller sizes in the same model. A timeout or a change of gate basis affects the conclusion.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L81) · [`Abc_CommandAbc9Exmap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L2551)

Symbols in the handler · [`Mio_IntallSimpleLibrary2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L2553) · [`Gia_ManKSatMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L2554) · [`Abc_Base2Log`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L2651) · [`Abc_TtReadHex`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L2667)

[`read_truth`](read_truth.md) · [`sat`](sat.md) · [`cec`](cec.md) · [Glossary](../glossary.md)
