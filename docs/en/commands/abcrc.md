# `abcrc`

[简体中文](../../zh/commands/abcrc.md)

Search for and execute abc.rc again.

![Locate abc.rc → Execute commands again → Updated session settings](../figures/abcrc.svg)

## When to use

Check the working directory and its parents when standard aliases are missing.

## Quick start

```abc
abcrc
```

## How it works

Check the file named in the log. Its commands run again in the current session and can replace settings.

The command interpreter loads startup settings and can expand one alias into several commands with arguments.

## Options

```text
abcrc [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | Jumps to usage despite the description printed in help | — |

## Pitfalls

For a reproducible session, start with `abc -s` and explicitly load a trusted `abc.rc`.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L99) · [`CmdCommandAbcrc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L411)

[`help`](help.md) · [`alias`](alias.md) · [`source`](source.md) · [Glossary](../glossary.md)
