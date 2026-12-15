# `source`

[简体中文](../../zh/commands/source.md)

Execute ABC commands from a text file. Echo lines with -x to locate the last command reached in a long flow.

![Open abc.rc → Execute its alias definitions → Query rw in this session · Each line runs in the current interpreter. After the file ends, rw still expands to rewrite.](../figures/source.svg)

## When to use

If you often repeat the same steps, save them one per line in a script and run it with `source`.

Aliases and shortcuts · `so = source -x`

## Quick start

```abc
source abc.rc
alias rw
```

Example output

```text
rw              rewrite
```

## How it works

Lines go back through the current interpreter. Aliases defined in the file remain available at the prompt.

The command interpreter loads startup settings and can expand one alias into several commands with arguments.

## Options

```text
source [-psxh] <file_name>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-i` | Source · Enable interactive input. Repeating this flag keeps it enabled | — |
| `-p` | supply prompt before reading each line | no |
| `-s` | silently ignore nonexistent file | no |
| `-x` | echo each line as it is executed | no |
| `-h` | print the command usage | — |

## Pitfalls

For a reproducible session, start with `abc -s` and explicitly load a trusted `abc.rc`.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L105) · [`CmdCommandSource`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L704)

Symbols in the handler · [`Cmd_FlagReadByName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L781) · [`Cmd_HistoryAddCommand`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L837) · [`Cmd_CommandExecute`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L846)

[`help`](help.md) · [`alias`](alias.md) · [Glossary](../glossary.md)
