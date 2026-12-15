# `&verify`

[简体中文](../../zh/commands/gia-verify.md)

Check a combinational design against a reference file. Verify interface and timing information when boxes are present.

![Current GIA and reference → Align interfaces and boxes → Check combinational behavior](../figures/gia-verify.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read examples/pilot.blif
strash
&get
&verify reference.aig
```

## How it works

Box interfaces and assumptions set the verification boundary. Match how the reference and current graphs treat them.

Combinational equivalence checking encodes differences between paired outputs. An assignment that activates a difference is a counterexample.

## Options

```text
&verify [-CT num] [-sydvh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-C num` | the max number of conflicts at a node | 1000 |
| `-T num` | approximate runtime limit in seconds | 0 |
| `-s` | toggle using sequential verification | no |
| `-y` | toggle producing object ID mapping (CEC only) | no |
| `-d` | toggle dumping AIGs to be compared | no |
| `-v` | toggle verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the port correspondence. Hitting a resource limit leaves the question open.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L122) · [`Abc_CommandAbc9Verify`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3257)

Symbols in the handler · [`Extra_FileNameCorrectPath`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3311) · [`Gia_ManVerifyWithBoxes`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3314)

[`cec`](cec.md) · [`miter`](miter.md) · [`sat`](sat.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
