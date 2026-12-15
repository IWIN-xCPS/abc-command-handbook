# `sleep`

[简体中文](../../zh/commands/sleep.md)

Pause for a number of seconds.

## When to use

An optional file must appear before the pause begins, so a missing file can stall a script.

## Quick start

```abc
sleep -N 0
```

## How it works

When synchronizing on file existence, a stale file can satisfy the condition early. Use a distinct filename per run.

The command interpreter loads startup settings and can expand one alias into several commands with arguments.

## Options

```text
sleep [-N <num>] [-h] <file_name>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N num` | time duration in seconds | 1 |
| `-h` | Show usage and return. | — |

## Pitfalls

For a reproducible session, start with `abc -s` and explicitly load a trusted `abc.rc`.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L96) · [`CmdCommandSleep`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L254)

[`help`](help.md) · [`alias`](alias.md) · [`source`](source.md) · [Glossary](../glossary.md)
