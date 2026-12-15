# `&gencex`

[简体中文](../../zh/commands/gia-gencex.md)

Find assignments asserting each miter output and write them to a file. Simulation and SAT search can be controlled separately.

![Miter outputs → Search for output = 1 → Write witness assignments](../figures/gia-gencex.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&gencex -C 1 -F hits.txt
```

Output files · `hits.txt`

Example output

```text
Information about 3 sat, 0 unsat, and 0 undecided primary outputs was written into file "hits.txt".
```

## How it works

`3 sat` means each of the three outputs has a satisfying input. Different outputs may use different vectors, so the report does not establish that one vector asserts all three.

A counterexample records an initial state and an input sequence. Replay should activate the reported output at the indicated frame.

## Options

```text
&gencex [-CM num] [-F file] [-stcbvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-C num` | the number of satisfying assignments | 1 |
| `-M num` | the max simulation runs before using SAT | 10 |
| `-F file` | the output file name | cexes.txt |
| `-s` | toggles using reverse simulation | yes |
| `-t` | toggles using SAT solving | yes |
| `-c` | toggles outputing care literals only | no |
| `-b` | toggles outputing the BLIF file | no |
| `-v` | toggles printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Restore the input and register correspondence after reordering. Trace format, bit order and frame numbering matter.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L128) · [`Abc_CommandAbc9GenCex`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L3850)

Symbols in the handler · [`Gia_GenerateCexes`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L3852) · [`Abc_CommandAbc9Bmci`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L3921)

[`write_cex`](write_cex.md) · [`read_cex`](read_cex.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
