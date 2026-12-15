# `unset`

[简体中文](../../zh/commands/unset.md)

Remove a session parameter binding. Set it again before replaying scripts that depend on it.

## When to use

Before running the example · [`set`](set.md)

## Quick start

```abc
set handbook_demo on
unset handbook_demo
```

## How it works

Check the listing from bare `set` for removal, then inspect the downstream command’s fallback behavior.

The command interpreter loads startup settings and can expand one alias into several commands with arguments.

## Options

```text
unset [-h] <name>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

For a reproducible session, start with `abc -s` and explicitly load a trusted `abc.rc`.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L107) · [`CmdCommandUnsetVariable`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L992)

[`help`](help.md) · [`alias`](alias.md) · [`source`](source.md) · [`set`](set.md) · [Glossary](../glossary.md)
