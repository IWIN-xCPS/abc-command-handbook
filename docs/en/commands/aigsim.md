# `aigsim`

[简体中文](../../zh/commands/aigsim.md)

Simulate two combinational AIG files with an optional input mask. Agreement proves equal functions only when every relevant assignment is covered.

![Two AIGs + input mask → Apply identical patterns → Compare sampled outputs](../figures/aigsim.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`write_aiger`](write_aiger.md)

## Quick start

```abc
read examples/lab/and2.blif
strash
write_aiger orig.aig
aigsim orig.aig orig.aig
```

Output files · `orig.aig`

Example output

```text
OK patterns=4 rounds=1 time=0.000s
```

## How it works

With only two inputs, the example’s `patterns=4` covers `00`, `01`, `10` and `11`. Comparing a file with itself provides a basic check of file loading and comparison.

Simulation propagates patterns through the logic and samples outputs. Bit-parallel simulation processes several patterns in a machine word.

## Options

```text
aigsim -M <str> [-vh] <file1> <file2>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-M <str>` | mask to select inputs for simulation | unused |
| `-v` | toggle verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Record pattern count, seed and frame count. A finite sample with no discrepancy still calls for formal checking.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L93) · [`Abc_CommandAigSim`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L223)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [`write_aiger`](write_aiger.md) · [Glossary](../glossary.md)
