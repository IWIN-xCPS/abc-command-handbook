# `version`

[简体中文](../../zh/commands/version.md)

Print the ABC version string.

## When to use

Record the source revision and build configuration alongside it.

## Quick start

```abc
version
```

Example output

```text
UC Berkeley, ABC 1.01 (compiled Dec 15 2026 15:12:58)
```

## How it works

This build prints `ABC 1.01` and a build timestamp. Several source revisions can share that version string.

The command interpreter loads startup settings and can expand one alias into several commands with arguments.

## Options

```text
version [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

For a reproducible session, start with `abc -s` and explicitly load a trusted `abc.rc`.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L119) · [`CmdCommandVersion`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L3072)

[`help`](help.md) · [`alias`](alias.md) · [`source`](source.md) · [Glossary](../glossary.md)
