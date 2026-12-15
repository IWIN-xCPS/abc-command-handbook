# `&equiv3`

[简体中文](../../zh/commands/gia-equiv3.md)

Filter sequential equivalence conjectures with rarity-based simulation. Adjust sample size and restart interval.

![Candidate signal pairs → Simulate rare states → Drop pairs that diverge](../figures/gia-equiv3.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
&get
&equiv3 -F 4 -R 2 -v
```

Example output

```text
Rarity equiv filtering with 50 words, 4 frames, 2 rounds, 0 seed, and 0 sec timeout.
Initial  :  Equiv classes: Const1 =     3. Class =     0. Lit =     3.
Round   0:  Equiv classes: Const1 =     0. Class =     0. Lit =     0.
All equivalences are refined away.
```

## How it works

`-F 4 -R 2` allows up to two rounds of four frames each. The second round is unnecessary if the first eliminates every candidate.

Structural choices retain functionally equivalent subgraphs in an equivalence class. A choice-aware mapper can explore several implementations.

## Options

```text
&equiv3 [-FWRSNT num] [-mxlvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F num` | the max number of frames for BMC | 20 |
| `-W num` | the number of words to simulate | 50 |
| `-B num` | Source · Set a nonnegative bin size | — |
| `-R num` | the max number of simulation rounds | 0 |
| `-S num` | the number of rounds before a restart | 0 |
| `-N num` | random number seed (1 <= num <= 1000) | 0 |
| `-T num` | runtime limit in seconds for all rounds | 0 |
| `-m` | toggle miter vs. any circuit | circuit |
| `-x` | toggle using the current CEX to perform refinement | no |
| `-l` | toggle considering only latch output equivalences | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Alternatives add graph nodes. Compare final area and depth under identical settings and check that intermediate passes preserve choices.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L127) · [`Abc_CommandAbc9Equiv3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2489)

Symbols in the handler · [`Ssw_RarSignalFilterGia`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2491) · [`Ssw_RarSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2494)

[`dch`](dch.md) · [`&dch`](gia-dch.md) · [`if`](if.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
