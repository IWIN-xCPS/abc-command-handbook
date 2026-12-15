# `&fraig`

[简体中文](../../zh/commands/gia-fraig.md)

Combine simulation and SAT to identify equivalent combinational nodes in the GIA. A larger conflict budget allows more work on difficult comparisons.

![Compare signatures → Can u and v differ? → Merge only after proof · A SAT query can disprove equality with one witness. In the sample simulation alone separates every pair, so no SAT call is needed.](../figures/gia-fraig.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&fraig -v
&ps
```

Example output

```text
Simulating 4 words for 10 rounds. SAT solving with 1000000 conflicts.
cst =      20  cls =      0  lit =      20  unused =      10  proof =     0
cst =       0  cls =      1  lit =       2  unused =      27  proof =     0
…
Time =     0.00 sec
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
```

## How it works

`Performed 0 SAT calls` appears because simulation separated every candidate pair. Raising the conflict budget would leave the solver with the same empty set of candidates.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&fraig [-JWRILDCNPMEO <num>] [-F filename] [-rmdckngxyzusopwqvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-J num` | the solver type | 2 |
| `-W num` | the number of simulation words | 4; -u uses 2 |
| `-R num` | the number of simulation rounds | 10 |
| `-I num` | the sweeping stop heuristic (-z); iteration limit otherwise | 2000 |
| `-L num` | the max number of levels of nodes to consider | 0 |
| `-D num` | the max speculative reduction steps (unused with -z) | 0 |
| `-C num` | the max number of conflicts at a node | 1000000 |
| `-N num` | the min number of calls to recycle the solver | 500 |
| `-P num` | the number of pattern generation iterations | 100 |
| `-M num` | the node count limit to call the old sweeper | 0 |
| `-E num` | -z max conflicts = min(C, E * gain^2) (0 = use -C) | 25000 |
| `-O num` | -u max fanout levels for observability don't-cares (0..32) | 3 |
| `-F file` | the file name to dump primary output information | none |
| `-r` | toggle the use of AIG rewriting | no |
| `-m` | toggle miter vs. any circuit | circuit |
| `-d` | toggle using double output miters | no |
| `-c` | toggle using circuit-based solver | no |
| `-k` | toggle using logic cones in the SAT solver | no |
| `-n` | toggle using new implementation | no |
| `-g` | toggle using another new implementation | no |
| `-x` | toggle using another new implementation | no |
| `-y` | toggle using another new implementation | no |
| `-z` | toggle sweeping with cached local proofs | no |
| `-u` | toggle one-pass ODC constant removal (-C shared across care cubes) | no |
| `-s` | toggle dumping equivalences into a file | no |
| `-o` | toggle using the old SAT sweeper | no |
| `-p` | toggle trying to prove when running the old SAT sweeper | no |
| `-w` | toggle printing even more verbose information | no |
| `-q` | toggle recording mappings for an initialized boundary miter | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L130) · [`Abc_CommandAbc9Fraig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2858)

Symbols in the handler · [`Cec4_ManSetParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2861) · [`Cec2_ManSimulateTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2862) · [`Cec3_ManSimulateTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2863) · [`Cec4_ManSimulateTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2864) · [`Cec4_ManSimulateTest5`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2865)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
