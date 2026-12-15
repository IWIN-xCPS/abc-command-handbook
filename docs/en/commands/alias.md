# `alias`

[简体中文](../../zh/commands/alias.md)

List, inspect or define aliases. Query resyn2 to see which optimization passes a script actually requests.

![Query the script name → Decode its shortcuts → Read ten passes in order · Querying alias resyn2 prints its definition. Running resyn2 executes it. The z in rwz permits a rewrite that saves no nodes.](../figures/alias.svg)

## When to use

When you see a shortcut such as `rwz` in a script, use `alias rwz` to see what it runs.

## Quick start

Start ABC in the handbook root and enter `source abc.rc` to load the aliases used below.

```abc
alias resyn2
```

Example output

```text
resyn2          b; rw; rf; b; rw; rwz; b; rfz; rwz; b
```

## How it works

In this expansion, `b` balances and `rwz` allows zero-gain rewriting. Query the shortcuts themselves to trace their arguments.

The command interpreter loads startup settings and can expand one alias into several commands with arguments.

## Options

```text
alias [-h] [command [string]]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

Querying an undefined alias produces no output. Enter `alias` to list the aliases in the current session.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L102) · [`CmdCommandAlias`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L541)

[`help`](help.md) · [`source`](source.md) · [Glossary](../glossary.md)
