# `&init1`

[简体中文](../../zh/commands/gia-init1.md)

Complement both sides of registers initialized to one. Use `&read -s` on an ordinary AIGER file with nonzero initialization to preserve the initial-value vector.

![Register starts at 1 → Invert D and Q polarities → Equivalent zero start · Store ¬Q instead of Q. Complementing both the register input and the readout preserves the logical trace.](../figures/gia-init1.svg)

## When to use

Before running the example · [`&read`](gia-read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
&read -s initialized.aig
&init1
```

## How it works

Storing the complement of state bit q represents an initial one by zero. Invert the read side to recover q and the write side to keep that encoding on the next cycle.

Register outputs supply the present state and their inputs define the next state. Identical combinational logic can produce different traces under different reset values.

## Options

```text
&init1 [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Separate ports from register boundaries. Track state correspondence and check changes under sequential semantics.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L143) · [`Abc_CommandAbc9Init1`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4874)

Symbols in the handler · [`Gia_ManFlipInit1`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4876)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`&read`](gia-read.md) · [Glossary](../glossary.md)
