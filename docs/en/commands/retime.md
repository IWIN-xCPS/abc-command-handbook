# `retime`

[简体中文](../../zh/commands/retime.md)

Move registers using a selected mode to optimize delay or register count. Check cycle-by-cycle behavior afterward.

![Register between f and g → Move forward through g → Register after g · Q marks a register. Moving it across g changes the delay on each side. Match the new initial value to the original behavior.](../figures/retime.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

Aliases and shortcuts · `r3 = retime -M 3` · `r3b = retime -M 3 -b` · `r3f = retime -M 3 -f` · `ret`

## Quick start

```abc
read examples/flows/safe.blif
strash
retime -M 5
print_stats
```

Example output

```text
interlock                     : i/o =    1/    1  lat =    2  nd =     3  edge =      6  cube =     3  lev = 1
```

## How it works

Mode 5 first runs mode 3 for area, then mode 4 for delay. Two registers remain in this example.

Retiming moves registers across logic to redistribute depth among stages. Feedback loops and initial-state constraints limit legal moves.

## Options

```text
retime [-MD num] [-fbsovh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-M num` | the retiming algorithm to use | 5 |
| `-D num` | the minimum delay target (0=unused) | 0 |
| `-f` | enables forward-only retiming in modes 3,4,5 | no |
| `-b` | enables backward-only retiming in modes 3,4,5 | no |
| `-s` | enables retiming one step only in mode 4 | no |
| `-o` | enables usind old flop naming conventions | no |
| `-v` | enables verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Compare both register count and longest path. Use sequential verification when state encoding changes.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L112) · [`Abc_CommandRetime`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L1174)

Symbols in the handler · [`Abc_NtkGetChoiceNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L1271) · [`Abc_NtkToLogic`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L1277) · [`Abc_NtkRetime`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L1279) · [`Abc_NtkToSop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L1286)

[`dsec`](dsec.md) · [`print_level`](print_level.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
