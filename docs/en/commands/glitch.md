# `glitch`

[简体中文](../../zh/commands/glitch.md)

Estimate transitions due to glitches beyond ordinary switching by random simulation. The assumed input activity affects this estimate.

![Random input transitions → Simulate extra toggles → Glitch overhead (%)](../figures/glitch.svg)

## When to use

The example uses a LUT-mapped network in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`if`](if.md)

## Quick start

```abc
read examples/pilot.blif
strash
if -K 4
glitch -N 100
```

Example output

```text
Glitching adds    0.01 % of signal transitions, compared to switching.
```

## How it works

`-N 100` sets the pattern count and `-P` sets the average interval between input changes. The reported `0.01 %` measures extra transitions relative to ordinary switching and cannot directly predict power increase.

Simulation propagates patterns through the logic and samples outputs. Bit-parallel simulation processes several patterns in a machine word.

## Options

```text
glitch [-NP <num>] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N <num>` | the number of random patterns to use (0 < num < 1000000) | 4000 |
| `-P <num>` | once in how many cycles an input changes its value | 8 |
| `-v` | toggle printing optimization summary | yes |
| `-h` | print the command usage | — |

## Pitfalls

Record pattern count, seed and frame count. A finite sample with no discrepancy still calls for formal checking.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L76) · [`Abc_CommandGlitch`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L457)

Symbols in the handler · [`Abc_NtkGetFaninMax`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L512) · [`Abc_NtkMfsTotalGlitching`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L513)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [`if`](if.md) · [Glossary](../glossary.md)
