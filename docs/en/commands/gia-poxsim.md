# `&poxsim`

[简体中文](../../zh/commands/gia-poxsim.md)

Propagate unknown values across frames of a multi-output sequential miter to see which outputs still depend on uncertain signals.

![Unknown X values → Propagate across frames → Find affected outputs](../figures/gia-poxsim.svg)

## When to use

Before running the example · [`&read`](gia-read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
&read properties.aig
&poxsim -F 4
```

## How it works

Registers start at zero and primary inputs take X in every frame. The pass records when each output first becomes X and can stop once every output has done so.

Simulation propagates patterns through the logic and samples outputs. Bit-parallel simulation processes several patterns in a machine word.

## Options

```text
&poxsim [-F num] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F num` | the number of timeframes | 1000 |
| `-v` | toggles printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Record pattern count, seed and frame count. A finite sample with no discrepancy still calls for formal checking.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L123) · [`Abc_CommandAbc9PoXsim`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L3459)

Symbols in the handler · [`Gia_ManPoXSim`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L3461) · [`Abc_CommandAbc9Bmci`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L3490)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [`&read`](gia-read.md) · [Glossary](../glossary.md)
