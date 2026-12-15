# `read_blif`

[简体中文](../../zh/commands/read_blif.md)

Read a BLIF text netlist into the regular workspace as logic nodes or directly as an AIG.

![pilot.blif → Read local truth tables → 14 nodes, 19 cubes · With -a, the same logic uses 20 two-input ANDs. Both representations have seven levels.](../figures/read_blif.svg)

## When to use

For an ordinary `.blif` file, [`read`](read.md) is enough. Use `read_blif` to choose a parser or build an AND-inverter graph directly. The standard `abc.rc` alias is `rl`.

## Quick start

```abc
read_blif examples/pilot.blif
print_stats
```

The default gives `nd = 14`, `cube = 19` and `lev = 7`. A node represents a local logic function, which can take several input patterns to describe.

```abc
read_blif -a examples/pilot.blif
print_stats
cec examples/pilot.blif
```

With `-a` the AIG has `and = 20` and still has seven levels. [`cec`](cec.md) confirms equivalence with the original file. The printed `Estimate = 39` is an estimate.

## How it works

### Read a multiplexer from its cubes

In the sample, `.names sel left right mux` lists three inputs and one output. The cube `11- 1` makes the output true for `sel=1` and `left=1` regardless of `right`. The cube `0-1 1` covers `sel=0` and `right=1`. Together they give `mux = (sel ∧ left) ∨ (¬sel ∧ right)`.

The default `Io_ReadBlifMv` parses two-valued text. ABC flattens hierarchy as needed and converts the netlist to a logic network. The `-a` path takes precedence and calls `Io_ReadBlifAsAig` to construct the graph from the tables. One multiplexer node can become three two-input ANDs with complemented edges.

## Options

`read_blif [-nmach] <file>`. Each toggle reverses its setting.

| Argument | Default | Effect |
| --- | --- | --- |
| `<file>` | Required | Path to a BLIF text file. |
| `-n` | Off | Select the old parser without hierarchy support. |
| `-m` | Off | Only on the old parser path, save original names to a file such as `*_blif_names.txt`. |
| `-a` | Off | Build an AIG directly, bypassing `-n` and `-m`. |
| `-c` | On | Check the network after reading. |
| `-h` | — | Print usage. |

## Pitfalls

- The help’s “binary” refers to two-valued logic. Supply ordinary BLIF text. Export with [`write_blif`](write_blif.md).
- The `-a` parser recognizes a limited set of directives and stops scanning at `.end` or `.exdc`. Prefer the default path for hierarchy or external don’t-cares and review skipped-line warnings.
- A successful read replaces the current network and clears verification status.

## Source and further reading

- [Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L126) · `io.c`
- [Three reader paths](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L517-L596) · `io.c`
- [Two-valued BLIF parser](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioUtil.c#L119-L156) · `ioUtil.c`
- [Netlist-to-logic conversion](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioUtil.c#L241-L306) · `ioUtil.c`
- [Direct AIG construction](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioReadBlifAig.c#L118-L157) · `ioReadBlifAig.c`
- [Direct reader directives](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioReadBlifAig.c#L518-L539) · `ioReadBlifAig.c`
- [Saving and transferring names](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abc/abcNames.c#L712-L779) · `abcNames.c`

- The logic-gate section of [Berkeley Logic Interchange Format](https://people.eecs.berkeley.edu/~alanmi/publications/other/blif.pdf) explains `.names` column order and covers.
