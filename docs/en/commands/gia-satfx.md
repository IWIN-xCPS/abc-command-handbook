# `&satfx`

[简体中文](../../zh/commands/gia-satfx.md)

Use SAT to extract factors that multiple functions can share. Separate the number of rounds from the divisors extracted per round.

![Multiple functions → Choose factors with SAT → Extract shared logic · A new divisor costs logic. Reusing it must save more than it costs for a net reduction.](../figures/gia-satfx.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&satfx -I 1
```

Example output

```text
Iteration 0 (Aux = 1019)
.i 10
.o 1
…
Cubes = 1.  Reduced = 2.  Lits = 8
Divisors = 29.
```

## How it works

Factoring adds a shared node. Reuse must save enough logic across consumers to pay for this new node. By default the command decomposes the first output. The last two dashes in `11111111--` mean those inputs do not affect this cube.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&satfx [-ID num] [-dvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-I num` | the number of iterations of divisor extraction | 5 |
| `-D num` | the number of divisors to extract in each iteration | 10 |
| `-d` | toggles decomposing the first output | yes |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L166) · [`Abc_CommandAbc9SatFx`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4820)

Symbols in the handler · [`Bmc_FxCompute`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4822) · [`Bmc_FxComputeOne`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4823)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
