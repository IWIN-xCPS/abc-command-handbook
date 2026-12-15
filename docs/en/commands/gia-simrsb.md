# `&simrsb`

[简体中文](../../zh/commands/gia-simrsb.md)

Try resubstitution using simulation data on a combinational graph. Generate patterns first and use the parsed candidate switch -N.

![Simulation vectors → Compare internal responses → Try signal substitution](../figures/gia-simrsb.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&sim_gen`](gia-sim_gen.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&sim_gen
&simrsb
```

Example output

```text
Generated 256 random patterns (4 64-bit data words) for each input of the AIG.
Simulating 256 patterns leads to 30 unique objects (100.00 % out of 30). Const0 = 0. Const1 = 0.
Can resubstitute 3 nodes (15.00 % out of 20) (Bufs = 3 Invs = 0)  Time =     0.00 sec
```

## How it works

The 256 patterns identify three resubstitution candidates. Set the candidate count with `-N` and verify function before replacement.

Simulation propagates patterns through the logic and samples outputs. Bit-parallel simulation processes several patterns in a machine word.

## Options

```text
&simrsb [-N num] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N num` | Source · Candidate count, initially 32. Help labels this `-C` | — |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |
| `-C num` | **Help only**. the number of candidates to try | 32 |

## Pitfalls

Record pattern count, seed and frame count. A finite sample with no discrepancy still calls for formal checking.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L77) · [`Abc_CommandAbc9SimRsb`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1080)

Symbols in the handler · [`Gia_ManSimRsb`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1082)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&sim_gen`](gia-sim_gen.md) · [Glossary](../glossary.md)
