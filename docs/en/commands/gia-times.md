# `&times`

[简体中文](../../zh/commands/gia-times.md)

Replicate a design into parallel instances. Compare port and node counts as the copy count grows.

![One design → Create N parallel copies → Recount ports and nodes · Two copies have independent inputs. Duplicating the AND doubles its count but keeps the depth at one.](../figures/gia-times.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/lab/and2.blif
strash
&get
&times -N 2
&ps
```

Example output

```text
and2     : i/o =      4/      2  and =       2  lev =    1 (   1.00)  mem = 0.00 MB
```

## How it works

Two copies of the two-input AND give four inputs, two outputs and two ANDs, still one level deep.

Generators construct test instances from size or structure parameters. Holding the parameters fixed isolates the effect of later passes.

## Options

```text
&times [-N <num>] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N num` | number of copies to create | 2 |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the command usage | — |

## Pitfalls

Start small. Check whether the result lives in memory or on disk and watch for overwrites.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L161) · [`Abc_CommandAbc9Times`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4208)

Symbols in the handler · [`Gia_ManDupTimes`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4242)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
