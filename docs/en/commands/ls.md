# `ls`

[简体中文](../../zh/commands/ls.md)

List the files in ABC’s working directory.

## When to use

Check which files ABC can see when it cannot find an input.

## Quick start

```abc
ls
```

Example output

```text
 .                   ..                  abc.rc              examples
```

## How it works

Seeing both `abc.rc` and `examples` confirms the working directory for the relative paths in these examples.

The command interpreter loads startup settings and can expand one alias into several commands with arguments.

## Options

```text
ls [-l] [-b]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-l` | print in the long format | short |
| `-b` | print only .mv files | all |

## Pitfalls

For a reproducible session, start with `abc -s` and explicitly load a trusted `abc.rc`.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L114) · [`CmdCommandLs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L1647)

[`help`](help.md) · [`alias`](alias.md) · [`source`](source.md) · [Glossary](../glossary.md)
