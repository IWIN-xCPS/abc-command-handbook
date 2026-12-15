# `&deepsyn`

[简体中文](../../zh/commands/gia-deepsyn.md)

Search for a smaller graph across synthesis rounds. Limit time and consecutive unproductive rounds. Some modes also require an LMS library.

![Starting graph → Explore synthesis sequences → Track best size so far](../figures/gia-deepsyn.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&deepsyn -I 1 -J 1 -T 1 -v
&ps
```

Example output

```text
Completed 1 iterations without improvement in 0.03 seconds.
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
```

## How it works

The default path restarts each trial from a copy of the input and increments the seed. `-I` counts trials and `-J` limits steps without improvement within a trial.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&deepsyn [-IJTAS <num>] [-tcovh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-I <num>` | the number of iterations | 1 |
| `-J <num>` | the number of steps without improvements | 1000000000 |
| `-T <num>` | the timeout in seconds (0 = no timeout) | 0 |
| `-A <num>` | the number of nodes to stop (0 = no limit) | 0 |
| `-S <num>` | user-specified random seed (0 <= num <= 100) | 0 |
| `-t` | toggle using two-input LUTs | no |
| `-c` | toggle computing structural choices | no |
| `-o` | toggle using optimization | no |
| `-v` | toggle printing optimization summary | no |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L149) · [`Abc_CommandAbc9DeepSyn`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L4947)

Symbols in the handler · [`Gia_ManDeepSyn`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L4949) · [`Gia_ManDeepSyn2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L4950)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
