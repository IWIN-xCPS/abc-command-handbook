# `&transduction`

[简体中文](../../zh/commands/gia-transduction.md)

Try alternative connections in combinational logic while preserving the outputs.

## When to use

When reading an optimization script, check whether this step actually produced a new graph.

## Quick start

This entry cannot currently perform the operation.

## How it works

If you see `Transformation has failed`, no new graph was produced. The next `&ps` still describes the original circuit.

## Options

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-T num` | transduction type | 1 |
| `-S num` | fanin sort type | 0 |
| `-I num` | random seed to shuffle PIs (0 = no shuffle) | 0 |
| `-P num` | parameters for scripts | 0 |
| `-R num` | random seed to set all parameters (0 = no random) ( | 0 |
| `-V num` | verbosity level | 2 |
| `-t` | toggles using truth table instead of BDD | no |
| `-m` | toggles using MSPF instead of CSPF | no |
| `-n` | toggles printing with a new line | no |
| `-l` | toggles level preserving optimization | no |
| `-h` | prints the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L142) · [`Abc_CommandAbc9Transduction`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3391) · [Backend and limitations](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaTransduction.cpp#L149-L166)

Symbols in the handler · [`Gia_AigerRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3490) · [`Gia_ManTransductionTt`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3505) · [`Gia_ManTransductionBdd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3507)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [Glossary](../glossary.md)
