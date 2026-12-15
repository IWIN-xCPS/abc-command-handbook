# `&satclp`

[简体中文](../../zh/commands/gia-satclp.md)

Use SAT to collapse multiple logic levels into output functions.

## When to use

For a related task, see [`collapse`](collapse.md).

## Quick start

This command can stop ABC. Save your design and avoid trying it in your current session.

## How it works

Collapsing seeks an input cover for an output using a solver. An assertion aborts the process and yields no solver conclusion.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-C num` | the limit on the SOP size of one output | 1000 |
| `-L num` | the limit on the number of conflicts in one SAT call | 1000000 |
| `-c` | toggles using canonical ISOP computation | no |
| `-v` | toggles printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L167) · [`Abc_CommandAbc9SatClp`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4900)

Symbols in the handler · [`Bmc_CollapseOne`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4902)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [Glossary](../glossary.md)
