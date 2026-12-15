# `write_blif`

[简体中文](../../zh/commands/write_blif.md)

Export the current network as BLIF text for inspection, reloading or another logic tool.

![Parity on c, d and k → Write rows under .names → Read back the BLIF network · In the LUT example, the four patterns 001, 010, 100 and 111 have odd parity. Each gets a row with output 1.](../figures/write_blif.svg)

## When to use

Use this to save optimized logic or inspect functions after LUT mapping. To retain AND nodes and complemented edges, see [`write_aiger`](write_aiger.md). The standard alias is `wl`.

## Quick start

```abc
read examples/pilot.blif
strash
balance
write_blif balanced.blif
cec examples/pilot.blif balanced.blif
```

Save the balanced network as `balanced.blif`. [`cec`](cec.md) compares the two files and reports `Networks are equivalent.`.

```abc
read examples/pilot.blif
strash
if -K 4
write_blif lut4.blif
read_blif lut4.blif
print_stats
cec examples/pilot.blif
```

Map to LUTs with up to four inputs using [`if`](if.md), then export and reload. The reloaded logic network has `nd = 7` and `lev = 3`. It remains equivalent to the original file.

## How it works

### How a LUT appears in the file

In `lut4.blif` the table after `.names c d k parity` lists `001`, `010`, `100` and `111` for output 1. These are exactly the patterns with an odd number of ones. You can check any assignment against this table.

The default path builds a temporary netlist, converts unmapped functions to sum-of-products (SOP) as needed, and writes `.names` tables. Mapped cells can appear as `.gate` instances. Registers use `.latch`.

The special path can decompose a node for a given LUT structure. For example, `-S 44` describes a four-input leaf feeding a four-input root. The internal connection consumes one root input, leaving at most `4 + 4 − 1 = 7` external inputs. Feasibility also depends on the function.

## Options

`write_blif [-S str] [-jah] <file>`. Each toggle reverses its setting.

| Argument | Default | Effect |
| --- | --- | --- |
| `<file>` | Required | Destination, usually `.blif`. |
| `-S` | None | Two or three digits from 3 to 6. The last is the root size. Selects the special writer. |
| `-j` | Off | Select special BLIF writing. |
| `-a` | Off | With `-S` write hierarchical models for the chosen LUT structure. |
| `-h` | — | Print usage. |

## Pitfalls

- The `-j` and `-S` paths expect a logic network. A strashed AIG can trigger an assertion. The `-a` switch alone cannot select hierarchical writing.
- For files with library cells, supply the same cell definitions when reading back. Use [`read_blif`](read_blif.md) and equivalence checking to verify functionality independently of internal names.

## Source and further reading

- [Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L155) · `io.c`
- [Entry point and special writer](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2537-L2600) · `io.c`
- [Default netlist and SOP conversion](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioUtil.c#L428-L441) · `ioUtil.c`
- [Cells and covers](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioWriteBlif.c#L621-L669) · `ioWriteBlif.c`
- [LUT structure and input limits](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioWriteBlif.c#L985-L1026) · `ioWriteBlif.c`
- [Special writer preconditions](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioWriteBlif.c#L1398-L1414) · `ioWriteBlif.c`

- [Berkeley Logic Interchange Format](https://people.eecs.berkeley.edu/~alanmi/publications/other/blif.pdf) specifies `.names`, `.gate` and `.latch`.
