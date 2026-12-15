# `echo`

[简体中文](../../zh/commands/echo.md)

Print a progress marker.

## When to use

Echo the design name before each statistics block to separate runs in a batch log.

## Quick start

```abc
echo begin
```

Example output

```text
begin
```

## How it works

This prints `begin`. Pair start and end markers to identify the last block reached in a script.

The command interpreter loads startup settings and can expand one alias into several commands with arguments.

## Options

```text
echo [-h] string
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |
| `-n` | suppress newline at the end | — |

## Pitfalls

For a reproducible session, start with `abc -s` and explicitly load a trusted `abc.rc`.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L97) · [`CmdCommandEcho`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L313)

[`help`](help.md) · [`alias`](alias.md) · [`source`](source.md) · [Glossary](../glossary.md)
