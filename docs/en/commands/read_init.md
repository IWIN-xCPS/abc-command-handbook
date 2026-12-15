# `read_init`

[简体中文](../../zh/commands/read_init.md)

Set register initial values from a BENCH initialization file. Match its state names to the loaded design.

![BENCH initial state → Match register names → Updated initial values](../figures/read_init.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

Aliases and shortcuts · `ri`

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read examples/flows/bug.blif
strash
read_init state.init
```

## How it works

The handler duplicates the network before applying initial values. Compare the initialization counts with `print_latch`.

Register outputs supply the present state and their inputs define the next state. Identical combinational logic can produce different traces under different reset values.

## Options

```text
read_init [-h] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | prints the command summary | — |

## Pitfalls

Separate ports from register boundaries. Track state correspondence and check changes under sequential semantics.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L134) · [`IoCommandReadInit`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1273)

Symbols in the handler · [`Extra_FileNameGenericAppend`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1307) · [`Abc_NtkDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1315) · [`Io_ReadBenchInit`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1316)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
