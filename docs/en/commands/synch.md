# `synch`

[简体中文](../../zh/commands/synch.md)

Find and apply an input sequence that synchronizes possible initial states of a sequential network.

![Multiple possible starts → Apply a synchronizing word → Converge to a common state](../figures/synch.svg)

## When to use

Before running the example · [`read`](read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read machine.aig
synch
```

## How it works

With one file the command synchronizes that design and the current network and builds a sequential miter comparing them. The resulting miter still needs verification.

Register outputs supply the present state and their inputs define the next state. Identical combinational logic can produce different traces under different reset values.

## Options

```text
synch [-W <num>] [-vh] <file1> <file2>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-W num` | the number of simulation words | 32 |
| `-v` | toggle verbose output | yes |
| `-h` | print the command usage | — |

## Pitfalls

Separate ports from register boundaries. Track state correspondence and check changes under sequential semantics.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L124) · [`Abc_CommandSynch`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L2989)

Symbols in the handler · [`Abc_NtkDarSynch`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L2999) · [`Abc_NtkDarSynchOne`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3000) · [`Abc_NtkPrepareTwoNtks`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3045)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [Glossary](../glossary.md)
