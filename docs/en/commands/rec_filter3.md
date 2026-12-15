# `rec_filter3`

[简体中文](../../zh/commands/rec_filter3.md)

Inspect or tune exact late-input filtering and the winning-structure cache for a loaded LMS library. `-v` reports status without changing mode.

![Late input arrivals → Filter or reuse cached winner → Inspect cache hits with -v](../figures/rec_filter3.svg)

## When to use

The example maps the circuit to lookup tables (LUTs) first, then uses the mapping.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&if`](gia-if.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&if -y
rec_filter3 -v
```

Example output

```text
LMS: using built-in generated library (673080 bytes); exact winner cache enabled.
LMS late-input filtering is enabled.
LMS filtering: 30 queries, 440/1346 candidates visited (67.3% skipped), 0.01 MiB index.
LMS winner cache: 263/293 hits (89.8%), 0 replacements, 0 bypassed, 6.00 MiB.
```

## How it works

Here `263/293 hits` counts queries answered by the cache. The remaining 30 queries trigger filtering and visit just 440 of 1346 candidates.

A subgraph library stores implementations by local function for later reuse. It has a lifecycle separate from the current network.

## Options

```text
rec_filter3 [-c | -d | -v] [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-c` | enable filtering and an empty exact winning-structure cache | — |
| `-d` | disable filtering and caching (exact caching is on by default) | — |
| `-v` | print status and candidate statistics without changing mode | — |
| `-h` | Show usage | — |

## Pitfalls

Check library generation, variable limits and initialization. Save needed records before switching libraries.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L118) · [`Abc_CommandRecFilter3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1591)

Symbols in the handler · [`Abc_LmsFilterControl3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1593)

[`rec_start3`](rec_start3.md) · [`rec_add3`](rec_add3.md) · [`rec_ps3`](rec_ps3.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [`&if`](gia-if.md) · [Glossary](../glossary.md)
