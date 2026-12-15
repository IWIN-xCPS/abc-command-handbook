# `&mesh`

[简体中文](../../zh/commands/gia-mesh.md)

Use SAT to explore an AIG implementation within a grid and time bound. The graph must have one combinational output and at most twenty combinational inputs.

![Single-output AIG → Constrain grid and time → Check feasibility by SAT](../figures/gia-mesh.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/lab/and2.blif
strash
&get
&mesh -X 3 -Y 3 -T 3
```

Example output

```text
The graph has 2 inputs: a b   and 1 nodes: c=ab
SAT variable count is 207 (27 time vars + 27 graph vars + 144 config vars + 9 aux vars)
Finished adding 197 clauses. Started solving...
…
 1     *   c1   b0
 2     *   a0    *
```

## How it works

Check depth with `&ps` first. For an AND graph four levels deep, `-T 3` fails before the SAT call, even with a wider grid. The two-input AND uses just one active cell in the `3 × 3` mesh.

Physical estimates depend on matching logic objects to placement, connections or loads. Reordering nodes can change that correspondence.

## Options

```text
&mesh [-XYT num] [-sh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-X num` | horizontal size of the mesh (X >= 3) | 4 |
| `-Y num` | vertical size of the mesh (Y >= 3) | 4 |
| `-T num` | the latency of the mesh (T >= 2) | 3 |
| `-s` | toggle using new SAT solver Satoko | yes |
| `-h` | print the command usage | — |
| `-v` | **Help only**. toggle printing verbose information | yes |

## Pitfalls

Check coordinate units and netlist revision. Use external files generated for this design.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L85) · [`Abc_CommandAbc9Mesh`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1760)

Symbols in the handler · [`Bmc_MeshTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1762) · [`Bmc_MeshTest2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1763) · [`Gia_ManCoNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1825) · [`Gia_ManCiNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1830) · [`Gia_ManLevelNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1835)

[`map`](map.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
