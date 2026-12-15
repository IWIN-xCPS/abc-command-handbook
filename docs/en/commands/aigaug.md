# `aigaug`

[简体中文](../../zh/commands/aigaug.md)

Try random transformations at different points in an AND-inverter graph to generate structural variants.

## When to use

For a related task, see [`rewrite`](rewrite.md).

## Quick start

This command can stop ABC. Save your design and avoid trying it in your current session.

## How it works

To compare synthesis strategies, run `resyn` and `compress` separately on the same input. Record `and` and `lev` for each and use `cec` to check functionality.

An AIG represents logic with two-input ANDs and complemented edges. Shared subgraphs reduce the number of nodes freed by a local replacement.

## Options

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-z` | toggle using zero-cost replacements for rwr for aigaug | no |
| `-Z` | toggle using zero-cost replacements for ref for aigaug | no |
| `-d file` | record random synthesis decision made during augmentation [required filename; e.g., test.csv] | — |
| `-s num` | set the random seed for random augmentation | — |
| `-h` | print the command usage | — |
| `-v` | **Help only**. toggle verbose printout | no |

## Pitfalls

Keep the original network and compare both `and` and `lev`. Check equivalence after combinational optimization.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L114) · [`Abc_CommandAIGAugmentation`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L729)

Symbols in the handler · [`Rwr_Precompute`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L758) · [`Abc_NtkOrchRand`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L759) · [`Abc_NtkGetChoiceNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L827) · [`Abc_NtkObjNumMax`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L843) · [`Abc_NtkDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L849)

[`strash`](strash.md) · [`rewrite`](rewrite.md) · [`balance`](balance.md) · [`cec`](cec.md) · [Glossary](../glossary.md)
