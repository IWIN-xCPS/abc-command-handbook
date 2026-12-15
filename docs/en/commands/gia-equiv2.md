# `&equiv2`

[简体中文](../../zh/commands/gia-equiv2.md)

Filter sequential equivalence candidates through bounded checking rounds. Restrict the search to register outputs or refine with a stored witness.

![Sequential candidates → Check bounded traces → Prune disproved pairs](../figures/gia-equiv2.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
&get
&equiv2 -F 4 -R 2 -v
```

Example output

```text
Round   0:
Initial    : Equiv classes: Const1 =     3. Class =     0. Lit =     3.
Frame    0 : Equiv classes: Const1 =     3. Class =     0. Lit =     3.
…
Round   1:
All equivalences are refined away.
```

## How it works

`All equivalences are refined away` means counterexamples eliminated all candidate relations. This run leaves no candidate pairs to merge.

Structural choices retain functionally equivalent subgraphs in an equivalence class. A choice-aware mapper can explore several implementations.

## Options

```text
&equiv2 [-FCRTS num] [-xlvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F num` | the max number of frames for BMC | 20 |
| `-C num` | the max number of conflicts at a node | 500 |
| `-R num` | the max number of BMC rounds | 10 |
| `-T num` | runtime limit in seconds for all rounds | 0 |
| `-S num` | runtime limit in seconds for one round | 0 |
| `-x` | toggle using the current cex to perform refinement | no |
| `-l` | toggle considering only latch output equivalences | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Alternatives add graph nodes. Compare final area and depth under identical settings and check that intermediate passes preserve choices.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L126) · [`Abc_CommandAbc9Equiv2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2346)

Symbols in the handler · [`Ssw_SignalFilterGia`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2348)

[`dch`](dch.md) · [`&dch`](gia-dch.md) · [`if`](if.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
