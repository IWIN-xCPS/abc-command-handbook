# `sis`

[简体中文](../../zh/commands/sis.md)

Send a BLIF network to an external SIS command and reload the result. Use a trusted local SIS installation.

![BLIF network → Run external SIS command → Reload result into ABC](../figures/sis.svg)

## When to use

Before running the example · [`read`](read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read examples/pilot.blif
sis sweep
```

## How it works

The interface uses the fixed names `_sis_in.blif` and `_sis_out.blif` in the working directory. Give concurrent conversions separate directories.

The command interpreter loads startup settings and can expand one alias into several commands with arguments.

## Options

```text
sis [-h] <com>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | Help entry · print the command usage | — |

## Pitfalls

For a reproducible session, start with `abc -s` and explicitly load a trusted `abc.rc`.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L122) · [`CmdCommandSis`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L2140)

Symbols in the handler · [`Cmd_FlagReadByName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L2175) · [`Abc_NtkMapToSop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L2194) · [`Abc_NtkToSop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L2200) · [`Abc_NtkToNetlist`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L2201) · [`Io_WriteBlif`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L2207)

[`help`](help.md) · [`alias`](alias.md) · [`source`](source.md) · [`read`](read.md) · [Glossary](../glossary.md)
