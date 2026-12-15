# `print_box`

[简体中文](../../zh/commands/print_box.md)

Inspect the loaded box library to check complex block interfaces and timing models against the design.

![Box delay table → Output row × input column → Arc delay or missing arc](../figures/print_box.svg)

## When to use

Before running the example · [`read_box`](read_box.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read_box blocks.box
print_box
```

## How it works

Each delay-table row is an output and each column is an input. In the ordinary format a dash marks an absent timing arc, while zero denotes a present arc with zero delay.

Ports, internal nodes and levels describe different properties. Identify the network representation before choosing metrics.

## Options

```text
print_box [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | toggles enabling of verbose output | yes |
| `-h` | print the command usage | — |

## Pitfalls

AIG `and` and mapped `nd` count different objects. Structural statistics cannot establish equivalence.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L68) · [`If_CommandPrintBox`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L488)

Symbols in the handler · [`If_LibBoxPrint`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L521)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`print_level`](print_level.md) · [`read_box`](read_box.md) · [Glossary](../glossary.md)
