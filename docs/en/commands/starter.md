# `starter`

[简体中文](../../zh/commands/starter.md)

Run command lines from a file with a chosen concurrency limit.

![File of command lines → Limit concurrent jobs → Parallel execution](../figures/starter.svg)

## When to use

Verify that the file is trusted and jobs use separate outputs.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
starter -P 2 jobs.txt
```

## How it works

With `-C` each line names a benchmark to run through the same ABC commands. The controller counts toward the `-P` limit.

Scripts interpret commands in order. The network, library or configuration left by one step becomes the context for the next.

## Options

```text
starter [-P num] [-C cmd] [-vh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-P num` | the number of concurrent jobs including the controller | 3 |
| `-C cmd` | (optional) ABC command line to execute on benchmarks in &lt;file> | — |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Inspect alias expansions, paths and possible overwrites before running. Replay one step at a time and record statistics when debugging.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L125) · [`CmdCommandStarter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L2679)

Symbols in the handler · [`Cmd_RunStarter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L2681) · [`Io_FileOpen`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L2728) · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L2732)

[`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [Glossary](../glossary.md)
