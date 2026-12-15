# `irw`

[简体中文](../../zh/commands/irw.md)

Rewrite a combinational AIG with Ivy. Allow zero-gain replacements to change the structure available to later passes.

![Local AIG cone → Ivy rewrite with -z → Allow zero-gain changes](../figures/irw.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/pilot.blif
strash
irw
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  and =     20  lev =  7
```

## How it works

`-z` permits a local replacement using the same number of ANDs. The value of such a change may appear in `and` only when a later pass finds new sharing.

An AIG represents logic with two-input ANDs and complemented edges. Shared subgraphs reduce the number of nodes freed by a local replacement.

## Options

```text
irw [-lzvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-l` | toggle preserving the number of levels | yes |
| `-z` | toggle using zero-cost replacements | no |
| `-v` | toggle verbose printout | no |
| `-h` | print the command usage | — |

## Pitfalls

Keep the original network and compare both `and` and `lev`. Check equivalence after combinational optimization.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L115) · [`Abc_CommandIRewrite`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L1355)

Symbols in the handler · [`Abc_NtkIvyRewrite`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L1359)

[`strash`](strash.md) · [`rewrite`](rewrite.md) · [`balance`](balance.md) · [`cec`](cec.md) · [`read`](read.md) · [Glossary](../glossary.md)
