# `pipe`

[简体中文](../../zh/commands/pipe.md)

Insert register stages at every input of a combinational logic network. Account for the added latency when comparing outputs.

![Ten input signals → Register each input once → Q follows D one cycle later · Compare values one cycle apart. The startup sample depends on the new register initialization.](../figures/pipe.svg)

## When to use

Before running the example · [`read`](read.md)

## Quick start

```abc
read examples/pilot.blif
pipe -L 1
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =   10  nd =    24  edge =     39  cube =    29  lev = 7
```

## How it works

One stage on each of ten primary inputs yields `lat = 10`. The `lev = 7` statistic still measures combinational depth.

Register outputs supply the present state and their inputs define the next state. Identical combinational logic can produce different traces under different reset values.

## Options

```text
pipe [-L num] [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-L num` | the number of latches to insert | 5 |
| `-h` | print the command usage | — |

## Pitfalls

Separate ports from register boundaries. Track state correspondence and check changes under sequential semantics.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L111) · [`Abc_CommandPipe`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L966)

Symbols in the handler · [`Abc_NtkLatchPipe`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L971)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [Glossary](../glossary.md)
