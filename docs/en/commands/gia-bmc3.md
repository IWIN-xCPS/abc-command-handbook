# `&bmc3`

[简体中文](../../zh/commands/gia-bmc3.md)

Check successive GIA frames incrementally with CaDiCaL. If the frame limit is reached without a hit, report only the checked range.

![Frame 0 → Extend CaDiCaL incrementally → Check each new frame](../figures/gia-bmc3.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
&get
&bmc3 -F 5
```

Example output

```text
Problem "pipeline" is SATISFIABLE (solved by bmc3-cadical). Time = 0.001000 sec
```

## How it works

Here `SATISFIABLE` means a trace asserts a bad output. Spaced probing can return a longer witness than the shortest counterexample.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
&bmc3 [-FTCKMJ <num>] [-aeipwvsh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F <num>` | maximum frames to check (0 = unlimited) | 0 |
| `-T <num>` | wall-clock seconds (0 = unlimited, max 86400) | 0 |
| `-C <num>` | conflicts per query (0 = unlimited) | 0 |
| `-K <num>` | CNF cut size (3..9) | 6 |
| `-M <num>` | estimated memory budget in MiB (0 = unlimited) | 8192 |
| `-J <num>` | probe frames this far apart after a hard query (0 = off) | 0 |
| `-a` | toggle early activity-based SAT search | no |
| `-e` | toggle event-driven simulation of constant prefixes | yes |
| `-i` | toggle preprocessing isomorphic sequential property cones | no |
| `-p` | toggle register sweeping and balance-free rewriting | no |
| `-w` | toggle a short arbitrary-state safety check | yes |
| `-v` | toggle reporting completed frames | no |
| `-s` | toggle suppressing the final result | no |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L142) · [`Abc_CommandAbc9Bmc3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4835)

Symbols in the handler · [`Bmc_GiaSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4839) · [`Bmc_GiaPerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4895) · [`Abc_CexFreeP`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4903)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
