# `&stochsyn`

[简体中文](../../zh/commands/gia-stochsyn.md)

Run a supplied synthesis script on graph partitions and compare area and levels across partitions. Use a trusted script.

![Local graph partitions → Run a trusted script → Compare area and levels](../figures/gia-stochsyn.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read examples/pilot.blif
strash
&get
&stochsyn &b
```

## How it works

Each partition exposes different shared nodes to local optimization. Multiple rounds can produce different global results.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&stochsyn [-NMITSP <num>] [-dcvh] <script>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N <num>` | the max partition support size | 0 |
| `-M <num>` | the max partition size (in AIG nodes or LUTs) | 1000 |
| `-I <num>` | the number of iterations | 10 |
| `-T <num>` | the timeout in seconds (0 = no timeout) | 0 |
| `-S <num>` | user-specified random seed (0 <= num <= 100) | 0 |
| `-P <num>` | the number of concurrent processes (1 <= num <= 100) | 1 |
| `-d` | toggle using delay-aware synthesis (if the script supports it) | no |
| `-c` | toggle computing structural choices | no |
| `-v` | toggle printing optimization summary | no |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L152) · [`Abc_CommandAbc9StochSyn`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L5221)

Symbols in the handler · [`Gia_ManStochSyn`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L5223)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
