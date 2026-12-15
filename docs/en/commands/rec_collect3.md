# `rec_collect3`

[简体中文](../../zh/commands/rec_collect3.md)

Record selected functions and input arrivals from a six-input LMS library. Start with `-r` and supply a filename without switches to export.

![Six-input LMS matches → Record function and arrivals → Export samples](../figures/rec_collect3.svg)

## When to use

The example maps the circuit to lookup tables (LUTs) first, then uses the mapping.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&if`](gia-if.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&if -y
rec_collect3 -r
read examples/pilot.blif
strash
&get
&if -y
rec_collect3 samples.txt
```

Output files · `samples.txt`

Example output

```text
LMS: using built-in generated library (673080 bytes); exact winner cache enabled.
LMS: wrote 5 distinct truth/arrival samples.
```

## How it works

A sample captures both the function and its input arrival times. Different late inputs can favor different implementations of the same function, and the example writes 5 distinct samples.

A subgraph library stores implementations by local function for later reuse. It has a lifecycle separate from the current network.

## Options

```text
rec_collect3 [-r | -s] <samples.txt>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-r` | start/reset sampling of the loaded six-input library | — |
| `-s` | stop sampling; without switches write accumulated samples | — |
| `-h` | Show usage | — |

## Pitfalls

Check library generation, variable limits and initialization. Save needed records before switching libraries.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L113) · [`Abc_CommandRecCollect3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1626)

Symbols in the handler · [`Abc_LmsCollectControl3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1628)

[`rec_start3`](rec_start3.md) · [`rec_add3`](rec_add3.md) · [`rec_ps3`](rec_ps3.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [`&if`](gia-if.md) · [Glossary](../glossary.md)
