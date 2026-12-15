# `&rrr`

[简体中文](../../zh/commands/gia-rrr.md)

Combine redundancy removal with resubstitution and optionally split the search into partitions or restarts.

![Search partitions → Remove redundant logic → Reuse existing signals](../figures/gia-rrr.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&rrr -T 2
&ps
```

Example output

```text
i/o =     10/      3  and =      20  lev =    6 (   4.67)  mem = 0.00 MB
```

## How it works

The example falls from seven levels to six with 20 ANDs remaining. Compare the default single-addition resubstitution strategy `-X 0` with the multiple-addition strategy `-X 1`.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&rrr [-XYZNJKLBDRWTCGVPOAQS num] [-abdegh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-X num` | method | 0 |
| `-Y num` | flow | 0 |
| `-Z num` | partition | 0 |
| `-N num` | number of jobs to create by restarting or partitioning | 1 |
| `-J num` | number of threads | 1 |
| `-K num` | maximum partition size (0 = no partitioning) | 0 |
| `-L num` | minimum partition size | 0 |
| `-B num` | maximum number of partitions in parallel | 1 |
| `-D num` | maximum distance between node and new fanin (0 = no limit) | 0 |
| `-R num` | random number generator seed | 0 |
| `-W num` | number of simulation words | 10 |
| `-T num` | timeout in seconds (0 = no timeout) | 0 |
| `-C num` | conflict limit (0 = no limit) | 0 |
| `-G num` | fanin cost function (-1 = random) | -1 |
| `-V num` | scheduler verbosity level | 0 |
| `-P num` | partitioner verbosity level | 0 |
| `-O num` | optimizer verbosity level | 0 |
| `-A num` | analyzer verbosity level | 0 |
| `-Q num` | simulator verbosity level | 0 |
| `-S num` | SAT solver verbosity level | 0 |
| `-a` | use BDD-based analyzer (CSPF) | no |
| `-b` | use BDD-based analyzer (MSPF) | no |
| `-d` | ensure deterministic execution | yes |
| `-e` | apply "c2rs; dc2" after importing changes of partitions | no |
| `-g` | discard changes that increased the cost | yes |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L145) · [`Abc_CommandAbc9Rrr`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3947)

Symbols in the handler · [`Gia_ManRrr`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L4115)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
