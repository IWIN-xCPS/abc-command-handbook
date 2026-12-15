# `&lnetsim`

[简体中文](../../zh/commands/gia-lnetsim.md)

Simulate the current GIA on samples from the first file and write the resulting output vectors to the second.

![Input vector file → Simulate current GIA → Output vector file](../figures/gia-lnetsim.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read examples/pilot.blif
strash
&get
&lnetsim inputs.bin outputs.bin
```

## How it works

The `-v` report gives the fraction of ones in the input and output vectors. It counts every bit in the packed words, so padding can affect the reading.

Simulation propagates patterns through the logic and samples outputs. Bit-parallel simulation processes several patterns in a machine word.

## Options

```text
&lnetsim [-vh] <file> <file2>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | toggles verbose output | no |
| `-h` | prints the command usage | — |

## Pitfalls

Record pattern count, seed and frame count. A finite sample with no discrepancy still calls for formal checking.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L116) · [`Abc_CommandAbc9LNetSim`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2721)

Symbols in the handler · [`Gia_ManSimInfoPassTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2723)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
