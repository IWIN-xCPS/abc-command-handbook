# `mux_struct`

[简体中文](../../zh/commands/mux_struct.md)

Try to restructure the connections between multiplexers.

## When to use

Check for a new multiplexer structure before relying on this step in an older script.

## Quick start

This entry cannot currently perform the operation.

## How it works

For an alternative, transfer the AIG with `&get` and try `&blut -K 4`. It enables mux restructuring by default and `-m` turns it off.

An AIG represents logic with two-input ANDs and complemented edges. Shared subgraphs reduce the number of nodes freed by a local replacement.

## Options

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | print verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Keep the original network and compare both `and` and `lev`. Check equivalence after combinational optimization.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L105) · [`Abc_CommandMuxStruct`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L275)

Symbols in the handler · [`Abc_NtkMuxRestructure`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L281)

[`strash`](strash.md) · [`rewrite`](rewrite.md) · [`balance`](balance.md) · [`cec`](cec.md) · [Glossary](../glossary.md)
