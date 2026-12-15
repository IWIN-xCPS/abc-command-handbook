# `&rrr2`

[简体中文](../../zh/commands/gia-rrr2.md)

Try redundancy removal and resubstitution with the built-in SAT path. This build accepts one worker and can retain final polishing that grows neither area nor depth.

![Single SAT worker → Test removals and reuse → Check both area and depth](../figures/gia-rrr2.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&rrr2 -T 2
&ps
```

Example output

```text
i/o =     10/      3  and =      19  lev =    4 (   3.67)  mem = 0.00 MB
```

## How it works

By default a `dc3` pass runs before and after the main search. Use `-f -p` on the same input to disable both and compare node count and depth.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&rrr2 [-XYZNJKLBDRWTCGVPOAQSFHEMIU num] [-abcdefghpru]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-X num` | method | 5 |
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
| `-C num` | conflict limit (0 = no limit) | 1000 |
| `-G num` | fanin cost function (-1 = random) | -1 |
| `-V num` | scheduler verbosity (2 adds SAT encoding/solve times) | 0 |
| `-P num` | partitioner verbosity level | 0 |
| `-O num` | optimizer verbosity level | 0 |
| `-A num` | analyzer verbosity level | 0 |
| `-Q num` | simulator verbosity level | 0 |
| `-S num` | SAT solver verbosity level | 0 |
| `-F num` | cleanup: 0 = fixpoint, 1 = single sweep, 2 = selective | 2 |
| `-H num` | consecutive non-improving trials per target (-1 = unlimited) | 4 |
| `-E num` | ranked candidates per target (0 = all) | 32 |
| `-M num` | allowed level growth in percent (-1 = unlimited) | 0 |
| `-I num` | initial SAT conflicts before selective retries (0 = disabled) | 0 |
| `-U num` | initial SAT window depth (0 = full context) | 0 |
| `-a` | use BDD-based analyzer (CSPF) | no |
| `-b` | use BDD-based analyzer (MSPF) | no |
| `-c` | toggle direct multi-input AND clauses | yes |
| `-d` | ensure deterministic execution | yes |
| `-e` | apply "c2rs; dc2" after importing changes of partitions | no |
| `-f` | toggle level-preserving dc3 preprocessing | yes |
| `-g` | discard changes that increased the cost | yes |
| `-h` | print the command usage | — |
| `-p` | toggle dc3 polishing with nonincreasing area and levels | yes |
| `-r` | reset to the previous policy defaults (place before overrides) | — |
| `-u` | toggle counterexample generalization with observability | yes |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L146) · [`Abc_CommandAbc9Rrr2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L4173)

Symbols in the handler · [`Abc_MaxInt`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L4337) · [`Gia_ManXorNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L4415) · [`Gia_ManMuxNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L4415) · [`Gia_ManBufNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L4415) · [`Gia_ManDc3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L4420)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
