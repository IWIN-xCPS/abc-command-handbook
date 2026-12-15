# `help`

[简体中文](../../zh/commands/help.md)

Browse ABC commands by task to find the operation you need.

## When to use

Use `help` when you forget a command name or want to browse the available operations.

## Quick start

```abc
help
```

Example output

```text
      Welcome to ABC compiled on Dec 15 2026 15:12:54!
ABC9 commands:
 &acec            &acec2           &add1hot         &addflop
…
 %ufar            %write           inv_check        inv_get
 inv_min          inv_print        inv_ps           inv_put
```

## How it works

The listing groups registered commands. Follow the exact spelling to its option table, especially for prefixed variants.

The command interpreter loads startup settings and can expand one alias into several commands with arguments.

## Options

```text
help [-a] [-d] [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-a` | toggle printing hidden commands | no |
| `-d` | Run each listed command with `-h`. This can change the current design | no |
| `-h` | print the command usage | — |

## Pitfalls

Use `help` or `help -a` to list commands. `help -d` runs each command with `-h`. For example, [`&if -h`](gia-if.md) starts mapping when the GIA workspace contains a circuit. Save your design first.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L104) · [`CmdCommandHelp`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L650) · [`CmdCommandPrint`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmdUtils.c#L599)

[`alias`](alias.md) · [`source`](source.md) · [Glossary](../glossary.md)
