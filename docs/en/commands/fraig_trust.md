# `fraig_trust`

[简体中文](../../zh/commands/fraig_trust.md)

Reconstruct an AIG from an SOP network encoding choices. Check provenance because the encoded alternatives are assumed equivalent.

![Choice-encoded SOP → Trust encoded equivalence → Reconstruct AIG choices](../figures/fraig_trust.svg)

## When to use

Before running the example · [`read`](read.md)

Aliases and shortcuts · `ft`

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read choices.blif
fraig_trust
print_stats
```

## How it works

The command checks that the network resembles an AIG with choices before decoding them. An ordinary BLIF may parse as a sum-of-products network yet fail that structural check.

Structural choices retain functionally equivalent subgraphs in an equivalence class. A choice-aware mapper can explore several implementations.

## Options

```text
fraig_trust [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-d` | Source · Toggle duplication via `fDuplicate` | — |
| `-h` | print the command usage | — |

## Pitfalls

Alternatives add graph nodes. Compare final area and depth under identical settings and check that intermediate passes preserve choices.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L106) · [`Abc_CommandFraigTrust`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1002)

Symbols in the handler · [`Abc_NtkFraigTrust`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1033)

[`dch`](dch.md) · [`&dch`](gia-dch.md) · [`if`](if.md) · [`read`](read.md) · [Glossary](../glossary.md)
