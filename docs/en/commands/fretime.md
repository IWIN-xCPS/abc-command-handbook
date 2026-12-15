# `fretime`

[简体中文](../../zh/commands/fretime.md)

Use network flow to seek a retiming with fewer registers. Resolve structural choices before applying it.

![AIG without choices → Optimize using network flow → Seek fewer registers](../figures/fretime.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

Aliases and shortcuts · `fr`

## Quick start

```abc
read examples/flows/safe.blif
strash
fretime
print_stats
```

Example output

```text
interlock                     : i/o =    1/    1  lat =    2  and =      3  lev =  1
```

## How it works

Forward-only `-f` and backward-only `-b` are mutually exclusive. Enable just one when constraining movement.

Retiming moves registers across logic to redistribute depth among stages. Feedback loops and initial-state constraints limit legal moves.

## Options

```text
fretime [-M num] [-D num] [-fbvih]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-M num` | the maximum number of iterations | 999 |
| `-D num` | the maximum delay | none |
| `-f` | enables forward-only retiming | no |
| `-c` | very fast (but conserv.) delay constraints | no |
| `-g` | guarantees init state computation | no |
| `-b` | enables backward-only retiming | no |
| `-k` | blocks retiming over const nodes | no |
| `-i` | enables init state computation | yes |
| `-v` | enables verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Compare both register count and longest path. Use sequential verification when state encoding changes.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L114) · [`Abc_CommandFlowRetime`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L1476)

Symbols in the handler · [`Abc_FlowRetime_MinReg`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L1487) · [`Abc_NtkGetChoiceNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L1582)

[`retime`](retime.md) · [`dsec`](dsec.md) · [`print_level`](print_level.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
