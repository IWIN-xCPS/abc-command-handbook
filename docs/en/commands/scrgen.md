# `scrgen`

[简体中文](../../zh/commands/scrgen.md)

Generate an ABC batch script for a directory of inputs.

![Directory of designs → Generate commands per input → ABC batch script](../figures/scrgen.svg)

## When to use

Inspect its commands and output paths before sourcing it.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
scrgen -F batch.s -R copies -C ps
```

## How it works

Compare generated lines against the input directory. Inspect spaces in paths and how output names are assembled.

Relative paths start at the working directory of the ABC process. The same script can therefore select different designs.

## Options

```text
scrgen -F <str> -R <str> -C <str> -W <str> -ch
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F str` | the name of the script file | "test.s" |
| `-R str` | the directory to read files from | current |
| `-C str` | the sequence of commands to run | "ps" |
| `-W str` | the directory to write the resulting files | no writing |
| `-c` | toggle placing file in current/target dir | target |
| `-h` | print the command usage | — |

## Pitfalls

Use a scratch directory. Back up target files and check which paths the command enumerates or changes.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L115) · [`CmdCommandScrGen`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L1750)

Symbols in the handler · [`Extra_TimeStamp`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L1898)

[`read`](read.md) · [`write_blif`](write_blif.md) · [`source`](source.md) · [Glossary](../glossary.md)
