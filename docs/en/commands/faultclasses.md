# `faultclasses`

[简体中文](../../zh/commands/faultclasses.md)

Group equivalent faults in a mapped netlist to reduce redundant test targets. Generation mode writes a fault list.

![Mapped faults → Compare observable effects → Equivalent fault groups](../figures/faultclasses.svg)

## When to use

Before running the example · [`read_genlib`](read_genlib.md) → [`read`](read.md) → [`strash`](strash.md) → [`map`](map.md)

## Quick start

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
map
faultclasses -g
```

Output files · `examples/pilot_faults.txt`

Example output

```text
Generated fault list "examples/pilot_faults.txt" for network "pilot" with 13 nodes and 73 faults.
```

## How it works

`-g` creates 73 fault entries for 13 nodes. To determine which have equivalent observable effects, load this list with `read_fins` and then run classification.

A cell library associates Boolean functions with gates, areas and timing models. Available functions and input polarity affect feasible matches.

## Options

```text
faultclasses [-gcsvwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-g` | toggle generating a fault list for the current mapped network | no |
| `-c` | toggle using only stuck-at faults in the generated fault list | no |
| `-s` | toggle detecting sequential equivalence classes | no |
| `-v` | toggle verbose printout during computation | no |
| `-w` | toggle printing of resulting fault equivalence classes | no |
| `-h` | print the command usage | — |

## Pitfalls

The example writes `examples/pilot_faults.txt`. Save any earlier fault list before running it again.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L92) · [`Abc_CommandFaultClasses`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L146)

Symbols in the handler · [`Abc_NtkDetectClassesTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L148) · [`Abc_NtkGenFaultList`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L149) · [`Extra_FileNameGenericAppend`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L191) · [`Abc_NtkSpec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L191)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
