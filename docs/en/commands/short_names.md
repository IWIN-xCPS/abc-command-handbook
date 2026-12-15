# `short_names`

[简体中文](../../zh/commands/short_names.md)

Shorten input, output and latch names. Keep port names with `-k` if later checks match them by name.

![Ports and latch names → Assign short names → -k preserves port names](../figures/short_names.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/pilot.blif
strash
short_names
print_io
```

Example output

```text
Primary inputs (10):  0=pi0 1=pi1 2=pi2 3=pi3 4=pi4 5=pi5 6=pi6 7=pi7 8=pi8 9=pi9
Primary outputs (3): 0=po0 1=po1 2=po2
Latches (0):
```

## How it works

The example labels ten inputs `pi0` through `pi9` and starts the three outputs separately at `po0`. Save the original port order before renaming.

Formats impose different rules for ports, functions, latches and initial values. A conversion needs a representation the target can encode.

## Options

```text
short_names [-akh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-a` | toggle using simple character names for PIs/POs | no |
| `-k` | toggle keeping PI/PO names unchanged | no |
| `-h` | print the command usage | — |

## Pitfalls

Round-trip a small file and compare names and reset values. Preserve the original before exporting.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L135) · [`Abc_CommandShortNames`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2187)

Symbols in the handler · [`Abc_NtkCharNames`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2216) · [`Abc_NtkCleanNames`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2218) · [`Abc_NtkShortNames`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2220)

[`read`](read.md) · [`print_io`](print_io.md) · [`write_blif`](write_blif.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
