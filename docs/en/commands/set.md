# `set`

[简体中文](../../zh/commands/set.md)

Assign a session parameter.

## When to use

A setting affects an algorithm only if that code reads the named parameter.

Aliases and shortcuts · `sa = set autoexec ps`

## Quick start

```abc
set handbook_demo on
set
```

Example output

```text
capounix        MetaPl-Capo10.1
capowin         MetaPl-Capo10.1-Win32.exe
check
…
sisunix         sis
siswin          sis.exe
```

## How it works

Run without arguments before and after a change to compare the current names and values.

The command interpreter loads startup settings and can expand one alias into several commands with arguments.

## Options

```text
set [-h] <name> <value>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

For a reproducible session, start with `abc -s` and explicitly load a trusted `abc.rc`.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L106) · [`CmdCommandSetVariable`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L887)

[`help`](help.md) · [`alias`](alias.md) · [`source`](source.md) · [Glossary](../glossary.md)
