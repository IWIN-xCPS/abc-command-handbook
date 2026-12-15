# `autotuner`

[简体中文](../../zh/commands/autotuner.md)

Try optimization settings against designs listed in a file.

![Designs and settings → Assign trials to workers → Compare configurations](../figures/autotuner.svg)

## When to use

Review the configured commands and computation budget first.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
autotuner -N 5 -C tuning.txt -F designs.txt
```

## How it works

The concurrency budget includes the controller. With `-N 5` at most four slots remain for workers.

Scripts interpret commands in order. The network, library or configuration left by one step becomes the context for the next.

## Options

```text
autotuner [-N num] [-C file] [-F file] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N num` | the number of concurrent jobs including the controller | 3 |
| `-C cmd` | configuration file with settings for autotuning | — |
| `-F cmd` | list of AIGER files to be used for autotuning | — |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Inspect alias expansions, paths and possible overwrites before running. Replay one step at a time and record statistics when debugging.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L126) · [`CmdCommandAutoTuner`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L2764)

Symbols in the handler · [`Cmd_RunAutoTuner`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L2766) · [`Io_FileOpen`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L2828) · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L2832)

[`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [Glossary](../glossary.md)
