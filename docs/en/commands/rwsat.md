# `rwsat`

[简体中文](../../zh/commands/rwsat.md)

Hash first, then rewrite, balance, rewrite and refactor with relaxed level constraints to prepare a compact graph for SAT.

![Hash and rewrite → Balance and rewrite again → Refactor before solving · The alias ends with refactoring. Run sat separately on the optimized comparison circuit to obtain a verdict.](../figures/rwsat.svg)

## When to use

Before running the example · [`read`](read.md)

Start ABC in the handbook root. Enter `source abc.rc` to load the scripts, then run `alias rwsat` to inspect this sequence.

## Quick start

```abc
read examples/pilot.blif
rwsat
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  and =     19  lev =  4
```

## How it works

The script ends after refactoring, here with 19 ANDs at 4 levels. For a miter, follow with `sat` to check whether a difference can be activated.

```text
st
rw -l
b -l
rw -l
rf -l
```

## Options

This sequence is defined in `abc.rc`. To change a parameter, expand it and edit the individual step before replaying.

## Pitfalls

Inspect alias expansions, paths and possible overwrites before running. Replay one step at a time and record statistics when debugging.

## Source and further reading

[Script definition](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L118)

[`strash`](strash.md) · [`rewrite`](rewrite.md) · [`balance`](balance.md) · [`refactor`](refactor.md) · [`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [`read`](read.md) · [Glossary](../glossary.md)
