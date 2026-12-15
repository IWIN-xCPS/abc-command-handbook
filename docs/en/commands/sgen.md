# `sgen`

[简体中文](../../zh/commands/sgen.md)

Exercise the experimental script generator. Start with a small command count and a few iterations to inspect the result.

![Command count → Generate candidate script → Repeat for chosen trials](../figures/sgen.svg)

## When to use

Start with a small run to see the kinds of synthesis scripts the generator creates.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
sgen -N 3 -I 2
```

## How it works

Command count determines the candidate length and iteration count controls repeated trials. Both increase work.

Relative paths start at the working directory of the ABC process. The same script can therefore select different designs.

## Options

```text
sgen [-N num] [-I num] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N num` | the number of commands to use | 10 |
| `-I num` | the number of iterations to perform | 10 |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Use a scratch directory. Back up target files and check which paths the command enumerates or changes.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L120) · [`CmdCommandSGen`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L3109)

Symbols in the handler · [`Cmd_CommandSGen`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L3111)

[`read`](read.md) · [`write_blif`](write_blif.md) · [`source`](source.md) · [Glossary](../glossary.md)
