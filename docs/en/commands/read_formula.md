# `read_formula`

[简体中文](../../zh/commands/read_formula.md)

Create a logic network from a DSD expression. The asterisk denotes AND and the plus sign denotes XOR here.

![DSD expression → * means AND, + means XOR → Expression network](../figures/read_formula.svg)

## When to use

Start from a Boolean expression when you have no netlist.

## Quick start

```abc
read_formula a*b
print_stats
```

Example output

```text
dsd                           : i/o =    2/    1  lat =    0  nd =     1  edge =      2  cube =     1  lev = 1
```

## How it works

The example follows the DSD reader and produces one two-input node. Inspect its function with `print_factor`.

A truth table stores one output bit per input assignment. Each additional variable doubles its length.

## Options

```text
read_formula [-h] <formula>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-c` | Source · Toggle `fCheck`. No subsequent use was found | — |
| `-h` | prints the command summary | — |

## Pitfalls

Check bit order with a two-input AND. Permuting or complementing inputs or complementing the output changes the encoding.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L130) · [`IoCommandReadDsd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1045)

Symbols in the handler · [`Io_ReadDsd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1051)

[`read_truth`](read_truth.md) · [`print_dsd`](print_dsd.md) · [`print_io`](print_io.md) · [Glossary](../glossary.md)
