# `&satsyn`

[简体中文](../../zh/commands/gia-satsyn.md)

Use a SAT solver to look for an alternative implementation of a small region of logic.

## When to use

For a related task, see [`&syn2`](gia-syn2.md).

## Quick start

This entry cannot currently perform the operation.

## How it works

A replacement must preserve the output for every input. This command produces no replacement. If you see `Transformation has failed`, the original graph has not shrunk.

## Options

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N <num>` | Accept a window node limit. The backend is unimplemented | 0 |
| `-T <num>` | Accept a timeout in seconds, with zero for no limit. The backend is unimplemented | 0 |
| `-a` | toggle using xor-nodes | no |
| `-f` | toggle using additional feature | no |
| `-v` | toggle printing optimization summary | no |
| `-h` | print the command usage | — |
| `-O <num>` | **Help only**. the number of window outputs | 0 |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L151) · [`Abc_CommandAbc9SatSyn`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L5131) · [Backend and limitations](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaSatSyn.c#L48-L52)

Symbols in the handler · [`Gia_ManSyn`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L5133)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [Glossary](../glossary.md)
