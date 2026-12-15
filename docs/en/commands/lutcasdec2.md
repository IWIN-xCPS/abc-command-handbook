# `lutcasdec2`

[简体中文](../../zh/commands/lutcasdec2.md)

Search backward for a single-rail LUT cascade without SAT.

![Four-input AND → r₀ = x₃∧x₂ → r₁ = x₁∧x₀∧r₀ · The intermediate result occupies one input of the second LUT. Two remaining inputs complete the four-input AND.](../figures/lutcasdec2.svg)

## When to use

A timed-out search cannot rule out a feasible cascade.

## Quick start

```abc
lutcasdec2 -K 3 -M 2 -T 1 8000
```

Example output

```text
Realization of given 4-input function using 2 LUTs of at most 3 inputs:
r0 = 4'b1000( x3 x2 )
r1 = 8'b10000000( x1 x0 r0 )
Verified exhaustively. Heuristic solution; minimum not proved.
Search: 1 groups, 1 residuals. Total runtime = 0.000000 sec
```

## How it works

First compute `r0 = x3 ∧ x2`, then `r1 = x1 ∧ x0 ∧ r0`. `Verified exhaustively` covers every input assignment while minimum LUT count requires a separate argument.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

```text
lutcasdec2 [-KMBGTSL <num>] [-F file] [-Y string] [-dvh] [hex]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K <num>` | maximum LUT inputs, at least 2 | 6 |
| `-M <num>` | maximum LUT count, 1..64 | 64 |
| `-B <num>` | retained residuals per layer, 1..256 | 16 |
| `-G <num>` | PI groups tried per residual, 1..65536 | 512 |
| `-T <num>` | total search time limit in seconds | 0: unlimited |
| `-S <num>` | reproducible search seed | 0 |
| `-L <num>` | maximum functions to read with -F | 0: all |
| `-F <file>` | text file of hex truth tables, one per line (optional 0x) | — |
| `-Y <str>` | symmetric function, values at weights 0..N | — |
| `-d` | export verified lutcasdec2_*.blif and portable Verilog .v | — |
| `-v` | print search progress; with -F, print one result per function | — |
| `-h` | print this help | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L99) · [`Abc_CommandLutCasDec2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcCasDec2.c#L1117)

Symbols in the handler · [`Bmc_Cas2Usage`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcCasDec2.c#L1156) · [`Bmc_Cas2File`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcCasDec2.c#L1167) · [`Abc_TtSymFunGenerate`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcCasDec2.c#L1177) · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcCasDec2.c#L1187) · [`Bmc_Cas2ReadHex`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcCasDec2.c#L1193)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [Glossary](../glossary.md)
