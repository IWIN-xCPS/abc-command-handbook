# `unmap`

[简体中文](../../zh/commands/unmap.md)

Remove standard-cell bindings from the current network and express each gate function as a sum of products (SOP).

![Mapped gates → Remove library bindings → SOP node functions · The mapped pilot circuit keeps 13 nodes and 28 edges. The report now counts 16 product terms and omits area and delay.](../figures/unmap.svg)

## When to use

Use this on a gate network from [`map`](map.md) to inspect logic or retarget it to an FPGA. Record area, delay and the cell histogram first.

## Quick start

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
map
print_stats
unmap
print_stats
```

Both reports show 13 nodes, 28 edges and 4 levels. In the second, `cube = 16` counts product terms across SOPs. The area and delay fields disappear.

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
map
unmap
strash
if -K 4
print_stats
```

After unbinding, run [`strash`](strash.md) and repartition the logic with [`if`](if.md). This gives 7 nodes at depth 3.

## How it works

ABC visits gates in place, retrieves each SOP from the library, checks its variable count against the node’s fanin count and stores the expression in the network. Connections remain intact. For example, `XOR2` becomes `¬A·B + A·¬B`. It still occupies one node and contributes two product terms.

## Options

`unmap [-h]`

| Option | Initial value | Effect |
| --- | --- | --- |
| `-h` | — | Print usage. With no arguments the command performs the conversion. |

## Pitfalls

- The command checks for standard-cell bindings. Plain AIGs, LUT logic from `if` and networks already unbound do not qualify.
- Gate boundaries chosen during mapping remain in place. Reload the source file to recover the pre-mapping network.

## Source and further reading

- [Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L83) · [`Abc_CommandUnmap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1363-L1404)
- [`Abc_NtkMapToSopUsingLibrary`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abc/abcFunc.c#L1194-L1232) Retrieve gate functions and register each SOP.
