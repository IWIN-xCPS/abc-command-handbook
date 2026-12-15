# `xsim`

[简体中文](../../zh/commands/xsim.md)

Simulate a sequential AIG with 0, 1 and unknown X to track uncertainty from inputs or state.

![qr = 00, AND = 0 → qr = X0, AND = 0 → qr = XX, AND = X · X marks an unknown value. At frame 1 the other AND input is still 0, so the output remains known. At frame 2 both inputs are unknown.](../figures/xsim.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
xsim -F 3 -i
```

Example output

```text
Frame : Inputs : Latches : Outputs
 0 : x : 00 : 0
 1 : x : x0 : 0
 2 : x : xx : x
```

## How it works

The registers evolve from `00` through `x0` to `xx`. A known zero still forces the AND output low in frame 1, so the output first turns unknown in frame 2.

Simulation propagates patterns through the logic and samples outputs. Bit-parallel simulation processes several patterns in a machine word.

## Options

```text
xsim [-F num] [-isvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F num` | the number of frames to simulate | 10 |
| `-i` | toggle X-valued representation of inputs | no |
| `-s` | toggle X-valued representation of state | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Record pattern count, seed and frame count. A finite sample with no discrepancy still calls for formal checking.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L94) · [`Abc_CommandXsim`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L284)

Symbols in the handler · [`Abc_NtkXValueSimulate`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L292)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
