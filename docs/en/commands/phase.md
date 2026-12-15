# `phase`

[简体中文](../../zh/commands/phase.md)

Abstract periodic phases of a sequential graph. Use `-c` to translate a trace from the transformed graph to the original time scale.

![Skip startup prefix → Group periodic phases → Translate trace with -c](../figures/phase.svg)

## When to use

Before running the example · [`read`](read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read periodic.aig
phase -F 2
```

## How it works

The `-P` setting skips startup frames and `-F` sets the abstraction length. They describe the prefix and phase span of a periodic design separately.

Register outputs supply the present state and their inputs define the next state. Identical combinational logic can produce different traces under different reset values.

## Options

```text
phase [-FP <num>] [-ipcvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F num` | the number of frames to abstract | 0 |
| `-P num` | the number of prefix frames to skip | 0 |
| `-i` | toggle ignoring the initial state | no |
| `-p` | toggle printing statistics about generators | no |
| `-c` | update the current CEX derived for a new AIG after "phase" | — |
| `-v` | toggle verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Separate ports from register boundaries. Track state correspondence and check changes under sequential semantics.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L123) · [`Abc_CommandDarPhase`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L2840)

Symbols in the handler · [`Abc_NtkPhaseAbstract`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L2848) · [`Abc_CexTransformPhase`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L2926) · [`Abc_NtkToDar`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L2928) · [`Gia_ManFromAig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L2929) · [`Gia_ManSetFailedPoCex`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L2930)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [Glossary](../glossary.md)
