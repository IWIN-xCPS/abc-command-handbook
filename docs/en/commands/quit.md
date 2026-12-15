# `quit`

[简体中文](../../zh/commands/quit.md)

Exit the command interpreter.

## When to use

Export any network that must survive the session first.

Aliases and shortcuts · `q`

## Quick start

```abc
quit
```

## How it works

The interpreter stops taking commands on the exit signal. Put exports before it.

The command interpreter loads startup settings and can expand one alias into several commands with arguments.

## Options

```text
quit [-sh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |
| `-s` | frees all the memory before quitting | — |

## Pitfalls

For a reproducible session, start with `abc -s` and explicitly load a trusted `abc.rc`.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L98) · [`CmdCommandQuit`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L369)

[`help`](help.md) · [`alias`](alias.md) · [`source`](source.md) · [Glossary](../glossary.md)
