# `mvsis`

[简体中文](../../zh/commands/mvsis.md)

Exchange the network with an external MVSIS process through BLIF and invoke its command. Use a trusted local installation.

![Current network → Exchange BLIF with MVSIS → Reload processed network](../figures/mvsis.svg)

## When to use

Before running the example · [`read`](read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read examples/pilot.blif
mvsis fullsimp
```

## How it works

The interface unmaps a mapped network before handoff. Keep the original mapping for later standard-cell area comparisons.

The command interpreter loads startup settings and can expand one alias into several commands with arguments.

## Options

```text
mvsis [-h] <com>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | Help entry · print the command usage | — |

## Pitfalls

For a reproducible session, start with `abc -s` and explicitly load a trusted `abc.rc`.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L123) · [`CmdCommandMvsis`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L2282)

Symbols in the handler · [`Cmd_FlagReadByName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L2317) · [`Abc_NtkMapToSop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L2336) · [`Abc_NtkToSop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L2342) · [`Abc_NtkToNetlist`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L2343) · [`Io_WriteBlif`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L2349)

[`help`](help.md) · [`alias`](alias.md) · [`source`](source.md) · [`read`](read.md) · [Glossary](../glossary.md)
