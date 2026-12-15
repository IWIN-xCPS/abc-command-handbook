# `&trace`

[简体中文](../../zh/commands/gia-trace.md)

Intended to trace a mapped circuit’s critical path. It currently prints no path and writes no path file.

## When to use

The example maps the circuit to lookup tables (LUTs) first, then uses the mapping.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&if`](gia-if.md)

## Quick start

Use this example to see what the command returns.

```abc
read examples/pilot.blif
strash
&get
&if -K 4
&trace
```

## How it works

The body of `Gia_ManDelayTraceDump` is empty. `-F` accepts a filename without creating a file and `-v` prints nothing. Use `&ps` to inspect LUT levels.

## Options

```text
&trace [-F file] [-lcvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F file` | Accept an output path. This build has an empty tracing routine and creates no file | stdout |
| `-l` | Select the LUT library, incompatible with `-c`. This build produces no path report | no |
| `-c` | Select the cell library, incompatible with `-l`. This build produces no path report | no |
| `-v` | Toggle verbosity. This build emits no trace summary | no |
| `-h` | print the command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L132) · [`Abc_CommandAbc9Trace`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5972) · [Backend and limitations](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifTrace.c#L34)

Symbols in the handler · [`Gia_ManDelayTraceDump`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5974) · [`Gia_ManHasMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L6012)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
