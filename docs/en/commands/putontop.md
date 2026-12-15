# `putontop`

[简体中文](../../zh/commands/putontop.md)

Cascade combinational networks by connecting the file’s inputs to the current outputs. Verify the intermediate interface first.

![Current outputs → Connect to file inputs → Cascaded network](../figures/putontop.svg)

## When to use

Before running the example · [`read`](read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read lower.blif
putontop upper.blif
```

## How it works

Three lower outputs require three upper inputs. Registers on either side also prevent cascading.

A logic node can have several fanins and a local Boolean function. In sum-of-products form each product term corresponds to a cube.

## Options

```text
putontop [-h] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-c` | **No effect.** Does not change how combinational logic is handled. | — |
| `-h` | print the command usage | — |

## Pitfalls

Check the function representation. Conversion to SOP can produce many cubes even with a modest number of inputs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L122) · [`Abc_CommandPutOnTop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1034)

Symbols in the handler · [`Abc_NtkPutOnTop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1036) · [`Io_Read`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1062) · [`Abc_NtkToLogic`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1067)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [Glossary](../glossary.md)
