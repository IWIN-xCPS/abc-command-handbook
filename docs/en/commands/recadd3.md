# `recadd3`

[简体中文](../../zh/commands/recadd3.md)

Sample subgraphs across hashing, balancing, compression and mapping stages. Start `rec_start3` before this script.

![Active recorder → Sample six synthesis stages → Accumulate LMS alternatives](../figures/recadd3.svg)

## When to use

Before running the example · [`rec_start3`](rec_start3.md) → [`read`](read.md)

Start ABC in the handbook root. Enter `source abc.rc` to load the scripts, then run `alias recadd3` to inspect this sequence.

## Quick start

```abc
rec_start3 -K 6
read examples/pilot.blif
recadd3
rec_ps3
rec_stop3
```

Example output

```text
File name is not given on the command line. Starting a new record.
Library with 6 vars has 60 classes and 127 AIG subgraphs with 288 AND nodes.
Subgraphs tried                             =        701. (100.00 %)
…
Runtime: Other  =     0.00 sec ( 75.00 %)
Runtime: TOTAL  =     0.00 sec (100.00 %)
```

## How it works

Six calls to `rec_add3` try 701 subgraphs here and retain 127 across 60 function classes. Sampling the same design only after initial structural hashing covers 23 classes.

```text
st
rec_add3
b
rec_add3
dc2
rec_add3
if -K 8
bidec
st
rec_add3
dc2
rec_add3
if -g -K 6
st
rec_add3
```

## Options

This sequence is defined in `abc.rc`. To change a parameter, expand it and edit the individual step before replaying.

## Pitfalls

Inspect alias expansions, paths and possible overwrites before running. Replay one step at a time and record statistics when debugging.

## Source and further reading

[Script definition](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L148)

[`strash`](strash.md) · [`rec_add3`](rec_add3.md) · [`balance`](balance.md) · [`dc2`](dc2.md) · [`if`](if.md) · [`bidec`](bidec.md) · [`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [`rec_start3`](rec_start3.md) · [`read`](read.md) · [Glossary](../glossary.md)
