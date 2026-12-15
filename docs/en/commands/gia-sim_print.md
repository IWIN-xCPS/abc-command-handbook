# `&sim_print`

[简体中文](../../zh/commands/gia-sim_print.md)

Profile stored simulation patterns. The handler calls Gia_ManSimProfile despite a reference to file output in the help.

![Stored simulation vectors → Profile patterns → Read vector statistics](../figures/gia-sim_print.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&sim_gen`](gia-sim_gen.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&sim_gen -W 1
&sim_print
```

Example output

```text
Generated 64 random patterns (1 64-bit data words) for each input of the AIG.
Simulating 64 patterns leads to 28 unique objects (93.33 % out of 30). Const0 = 2. Const1 = 0.
Simulating 64 patterns leads to 28 unique objects (93.33 % out of 30). Const0 = 2. Const1 = 0.
```

## How it works

Thirty objects yield 28 distinct signatures here. Matching sample signatures need further equivalence checking.

Simulation propagates patterns through the logic and samples outputs. Bit-parallel simulation processes several patterns in a machine word.

## Options

```text
&sim_print [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Record pattern count, seed and frame count. A finite sample with no discrepancy still calls for formal checking.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L112) · [`Abc_CommandAbc9PrintSim`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2346)

Symbols in the handler · [`Gia_ManSimProfile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2348)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&sim_gen`](gia-sim_gen.md) · [Glossary](../glossary.md)
