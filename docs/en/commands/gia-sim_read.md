# `&sim_read`

[简体中文](../../zh/commands/gia-sim_read.md)

Load simulation vectors for a combinational graph. Match the input count and bit order used to create the file.

![Vector file → Match input count and order → Stored simulation patterns](../figures/gia-sim_read.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&sim_gen`](gia-sim_gen.md) → [`&sim_write`](gia-sim_write.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&sim_gen -W 1
&sim_write input.hex
&sim_read input.hex
&sim_print
```

Output files · `input.hex`

Example output

```text
Generated 64 random patterns (1 64-bit data words) for each input of the AIG.
Simulating 64 patterns leads to 28 unique objects (93.33 % out of 30). Const0 = 2. Const1 = 0.
Written 1 words of simulation data for 10 objects into file "input.hex".
Read 1 words of simulation data for 10 objects.
Simulating 64 patterns leads to 28 unique objects (93.33 % out of 30). Const0 = 2. Const1 = 0.
```

## How it works

This restores one word for each of ten objects. Comparing signature counts helps detect ordering problems.

Simulation propagates patterns through the logic and samples outputs. Bit-parallel simulation processes several patterns in a machine word.

## Options

```text
&sim_read [-W num] [-trovh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-W num` | the number of words to simulate | 4 |
| `-t` | toggle creating exhaustive simulation info | no |
| `-r` | toggle reversing MSB and LSB input variables | no |
| `-o` | toggle reading output information | no |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Record pattern count, seed and frame count. A finite sample with no discrepancy still calls for formal checking.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L110) · [`Abc_CommandAbc9ReadSim`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2096)

Symbols in the handler · [`Gia_ManCiNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2147) · [`Gia_ManSimPatSimOut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2155) · [`Gia_ManCoNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2169)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&sim_gen`](gia-sim_gen.md) · [`&sim_write`](gia-sim_write.md) · [Glossary](../glossary.md)
