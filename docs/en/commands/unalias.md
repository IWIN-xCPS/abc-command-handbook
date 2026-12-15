# `unalias`

[简体中文](../../zh/commands/unalias.md)

Remove named aliases from the session.

## When to use

Sourcing abc.rc restores the aliases defined there.

## Quick start

Start ABC in the handbook root and enter `source abc.rc` to load the aliases used below.

```abc
unalias rw
alias rw
```

## How it works

After removing a shortcut, a same-named built-in may still resolve. This build registers `ps` directly too.

The command interpreter loads startup settings and can expand one alias into several commands with arguments.

## Options

```text
unalias [-h] alias_names
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

For a reproducible session, start with `abc -s` and explicitly load a trusted `abc.rc`.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L103) · [`CmdCommandUnalias`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L598)

[`help`](help.md) · [`alias`](alias.md) · [`source`](source.md) · [Glossary](../glossary.md)
