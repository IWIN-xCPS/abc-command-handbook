# `&ps`

[简体中文](../../zh/commands/gia-ps.md)

Report node count, depth and available mapping information for the current GIA.

![Why are there two depths after &if -K 4? On pilot, &ps reports the AND graph first. The Mapping line measures the LUTs that cover it. One LUT can span several AND levels.](../figures/gia-ps.svg)

## When to use

Run this after [`&get`](gia-get.md) or between two `&` optimization steps. Ordinary [`print_stats`](print_stats.md) reads a different workspace.

## Quick start

```abc
read examples/pilot.blif
strash
&get -n
&ps -x
```

Use `-x` for plain text logs. This graph has 20 ANDs. `lev = 7 (5.33)` reports the maximum and average output depths.

```abc
read examples/pilot.blif
strash
&get -n
&if -K 4
&ps -l -x
```

After mapping, the first line still describes the underlying graph, with 22 ANDs at depth 7. `Mapping (K=4)` reports 7 lookup tables (LUTs), 24 edges and depth 3.

## How it works

A GIA can store both logic and a mapping that covers it. The first report counts graph nodes. Mapping statistics count LUTs or cells implementing that logic. Use `-l` to check the connection count. The example has four three-input and three four-input LUTs, giving 4×3 + 3×4 = 24 input connections, or 24÷7 ≈ 3.43 per LUT.

## Options

`&ps [-tpcnlmasozxbh] [-D file]`

### Common options

| Option | Initial value | Effect |
| --- | --- | --- |
| `-x` | off | Disable color. |
| `-l` | off | Show mapped LUT sizes. |
| `-o` | off | Show LUT mapping statistics at the outputs. |
| `-m` | off | Show multiplexer and XOR statistics. |
| `-z` | off | Skip the regular mapping summary. |
| `-D` | none | Write a statistics file whose contents depend on the mapping. |
| `-h` | — | Print usage. |

### Advanced options

| Option | Initial value | Effect |
| --- | --- | --- |
| `-b` | off | Inspect the saved best GIA. Requires a snapshot. |
| `-n` | off | Classify LUT functions up to input negation, permutation and output negation (NPN). |
| `-a` | off | Print miter statistics for equivalence checking and return early. |
| `-p` | off | Estimate switching activity. |
| `-c` | off | Report traversal frontier size. |
| `-s` | off | Print the slack distribution. |
| `-t` | off | Print tent statistics for bounded model checking. |

## Pitfalls

- `-z` suppresses the regular mapping summary. Explicit `-l`, `-n` and `-o` check for LUT mapping separately.
- `-D` can overwrite its destination. Use a writable path. For plain AIGs the file counts combinational ports in `input` and `output`, including register boundaries.

## Source and further reading

- [Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L125) · [`Abc_CommandAbc9Ps`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2424-L2524)
- [`Gia_ManPrintStats`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaMan.c#L498-L615) Report the graph and mapping separately.
- [`Gia_ManPrintLutStats / Gia_ManPrintOutputLutStats`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaMan.c#L617-L670) Dispatch optional profiles.
- [`Gia_ManLogAigStats`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaMan.c#L473-L485) Inspect fields in the plain graph report.
