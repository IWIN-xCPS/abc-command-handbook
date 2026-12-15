# `match`

[简体中文](../../zh/commands/match.md)

Use simulation to locate structural correspondences and changed regions between sequential designs before formal equivalence checking.

![Two sequential designs → Simulate correspondences → Localize changed regions](../figures/match.svg)

## When to use

When two sequential designs differ only slightly, first locate the regions worth checking.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
match original.aig optimized.aig
```

## How it works

The `-D` setting controls how far detected differences are extended. Inspect the original differences before widening the region to neighboring logic.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
match [-D num] [-mv] <file1> <file2>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-D num` | the distance for extending differences | 0 |
| `-m` | toggles miter vs. two networks | two networks |
| `-v` | toggles verbose output | yes |
| `-h` | Show usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L109) · [`Abc_CommandMatch`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1236)

Symbols in the handler · [`Abc_NtkDarMatch`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1246) · [`Abc_NtkPrepareTwoNtks`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1299)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [Glossary](../glossary.md)
