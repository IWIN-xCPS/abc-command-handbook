# `&dc2`

[简体中文](../../zh/commands/gia-dc2.md)

Run several rounds of balancing, rewriting and refactoring on the GIA to produce a new AND-inverter graph.

![What changed if the AND count stayed at 20? On pilot, the DAR passes regroup ANDs and replace local cones before returning the graph to GIA. The longest dependency chain shrinks by three levels.](../figures/gia-dc2.svg)

## When to use

Try `&dc2` to change local logic when one [`&b`](gia-b.md) pass only partly reduces depth. To keep several equivalent structures available for mapping, use [`&dch`](gia-dch.md).

## Quick start

```abc
read examples/pilot.blif
strash
&get -n
&ps -x
&dc2
&ps -x
```

Both [`&ps`](gia-ps.md) reports show 20 ANDs. Maximum depth drops from 7 to 4 and average output depth from 5.33 to 3.67.

```abc
read examples/pilot.blif
strash
&get -n
&dc2 -l
&ps -x
```

Disabling level updates still gives 20 ANDs and 4 levels. Try `&dc2 -v` to track individual passes.

## How it works

The command translates the GIA to an AIG for the DAR optimizer, runs a fixed sequence, then converts back and transfers timing data. Balancing changes grouping, rewriting searches small regions for equivalent implementations, and refactoring decomposes larger expressions.

For example, factor `a·b + a·c` into `a·(b+c)`. When both terms are private this saves one operation. If other users keep both products alive, the replacement may need extra nodes. Later passes allow zero-gain changes that expose new subexpressions for reuse. Look for `RewriteZ` and `RefactorZ` in the verbose log.

## Options

`&dc2 [-lvh]`

| Option | Initial value | Effect |
| --- | --- | --- |
| `-l` | on | Toggle level updates. The first rewrite always disables updates, then restores the selected setting. |
| `-v` | off | Print the stage names and graph statistics. |
| `-h` | — | Print usage. |

## Pitfalls

- `-l` leaves the balancing passes in place and gives no depth guarantee.
- The command replaces the GIA. Run it before [`&if`](gia-if.md) or [`&nf`](gia-nf.md) and compare the target metric after mapping.

## Source and further reading

- [Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L127) · [`Abc_CommandAbc9Dc2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2392-L2430)
- [`Gia_ManCompress2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaAig.c#L592-L605) Convert graphs and transfer timing data.
- [`Dar_ManCompress2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/dar/darScript.c#L235-L332) Inspect pass order, level controls and zero-gain rounds.

Mishchenko et al., [DAG-Aware AIG Rewriting](https://people.eecs.berkeley.edu/~alanmi/publications/2006/dac06_rwr.pdf), explains how shared logic affects replacement costs.
