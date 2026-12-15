# `history`

[简体中文](../../zh/commands/history.md)

Inspect recent commands by count or substring to reconstruct the order of an interactive experiment.

## When to use

Use it to retrace the commands that led to the current circuit.

Aliases and shortcuts · `hi`

## Quick start

```abc
history 5
```

## How it works

Entries come from the session history. A single batch invocation can yield an empty list.

The command interpreter loads startup settings and can expand one alias into several commands with arguments.

## Options

```text
history [-h] [substring] [num]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | Help entry · print the command usage | — |

## Pitfalls

For a reproducible session, start with `abc -s` and explicitly load a trusted `abc.rc`.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L100) · [`CmdCommandHistory`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L447)

Symbols in the handler · [`Abc_MaxInt`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L498)

[`help`](help.md) · [`alias`](alias.md) · [`source`](source.md) · [Glossary](../glossary.md)
