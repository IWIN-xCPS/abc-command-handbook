# `netexact`

[简体中文](../../zh/commands/netexact.md)

Use a configuration string to constrain joint synthesis of truth tables with equal input counts and explore sharing across outputs.

![Tables E8 and 96 → Search for shared logic → Adder carry and sum · C is the majority bit and S is parity. Synthesis can reuse internal nodes across these two outputs.](../figures/netexact.svg)

## When to use

Look for gates that several outputs with common inputs can share.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
netexact -C *222****** -E 10 E8 96
```

## How it works

The tables `E8` and `96` encode three-input majority and parity, the carry and sum of a full adder. Here `-E 10` limits edges.

Exact synthesis constrains node types, connections and target functions to find an implementation within a size bound.

## Options

```text
netexact -C <str> [-ELNSTV <num>] <truth[0]> ... <truth[m-1]>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-C <str>` | the configuration string (no default) | — |
| `-E <num>` | the max number of edges (default = no limit) | — |
| `-L <num>` | the max number of levels (default = no limit) | — |
| `-N <num>` | the max number of solutions (default = 1) | — |
| `-S <num>` | the random seed (default = 0) | — |
| `-T <num>` | the timeout in seconds (default = no timeout) | — |
| `-V <num>` | the verbosiness levels (default = 0) | — |
| `-v` | Source · Toggle verbose output | — |
| `-h` | Show usage | — |

## Pitfalls

Optimality requires excluding all smaller sizes in the same model. A timeout or a change of gate basis affects the conclusion.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L78) · [`Abc_CommandNetExact`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L2294)

Symbols in the handler · [`Tn_ReadHexTruth`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L2296) · [`Tn_SolveProblem`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L2297) · [`Abc_TtIsHexDigit`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L2392)

[`read_truth`](read_truth.md) · [`sat`](sat.md) · [`cec`](cec.md) · [Glossary](../glossary.md)
