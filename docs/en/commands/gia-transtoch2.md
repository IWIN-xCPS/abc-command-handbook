# `&transtoch2`

[简体中文](../../zh/commands/gia-transtoch2.md)

Try randomized transduction repeatedly in one thread, optionally supplying external don't-cares for a combinational graph.

![Combinational graph → Try randomized rewiring → Repeat in one thread](../figures/gia-transtoch2.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&transtoch2 -t -o -M 0 -N 1 -T 1
&ps
```

Example output

```text
*begin starting point 0: #nodes =    20
*                ite 0 : #nodes =    20
*  res  0              : #nodes =    20
…
best: 20
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
```

## How it works

For serial candidate evaluation, fix inputs and budget and track whether the best cost still improves across rounds. Here `-o` starts from the current graph, `-t` selects truth tables and `-T 1` sets a soft one-second budget. The external don’t-care file is optional.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&transtoch2 [-NMRVCBT num] [-mgrzftbsonqlh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N num` | number of restarts | 0 |
| `-M num` | number of hops (if; mfs2; strash) | 10 |
| `-R num` | random seed | 0 |
| `-V num` | verbosity level | 1 |
| `-C num` | costly internal-fanin trials per target, 0 = unlimited | 0 |
| `-B num` | MSPF restarts per pass before CSPF closure, 0 = unlimited | 0 |
| `-T num` | soft time budget in seconds, 0 = unlimited | 0 |
| `-m` | toggles using MSPF instead of CSPF | yes |
| `-g` | toggles using ResubShared | yes |
| `-r` | toggles resetting hop count when new minimum is found | yes |
| `-z` | toggles using "drf -z" instead of "if;mfs2;st" for hop | no |
| `-f` | toggles using "drf -z" instead of "&dc2" for ite | no |
| `-t` | force truth tables (at most 16 inputs) | — |
| `-b` | force BDDs (default: truth tables up to 12 inputs, BDDs otherwise) | — |
| `-s` | toggles starting from the smallest starting point | no |
| `-o` | toggles starting from the given AIG | no |
| `-n` | toggles printing with a new line | no |
| `-q` | hybrid CSPF trials when MSPF is enabled | no |
| `-l` | local fanin trials in all phases, with MSPF cleanup | no |
| `-h` | prints the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L143) · [`Abc_CommandAbc9TranStoch2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3707)

Symbols in the handler · [`Gia_ManTranStoch2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3709) · [`Gia_ManCiNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3855) · [`Gia_AigerRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3879) · [`Gia_ManCoNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3888)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
