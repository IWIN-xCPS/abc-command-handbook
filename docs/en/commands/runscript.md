# `runscript`

[简体中文](../../zh/commands/runscript.md)

Repeat a script. An asterisk can stand for the number generated from the starting value and increment for parameter sweeps.

![Start + step → Substitute * in script → Run each parameter value](../figures/runscript.svg)

## When to use

Before running the example · [`read`](read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read examples/pilot.blif
runscript -I 3 -S print_stats
```

## How it works

Without an asterisk each iteration executes the same command unchanged. A script that edits the network starts each round from the previous result unless it reloads the design.

Scripts interpret commands in order. The network, library or configuration left by one step becomes the context for the next.

## Options

```text
runscript [-IBA num] [-S str] [-rvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-I <num>` | the number of iterations | 10 |
| `-B <num>` | the starting number | 1 |
| `-A <num>` | the increment added in each iteration | 1 |
| `-S <str>` | the script to iterate | none |
| `-r` | toggle reversing the order of counting | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Inspect alias expansions, paths and possible overwrites before running. Replay one step at a time and record statistics when debugging.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L71) · [`Abc_CommandRunScript`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L283)

Symbols in the handler · [`Cmd_CommandExecute`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L352)

[`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [`read`](read.md) · [Glossary](../glossary.md)
