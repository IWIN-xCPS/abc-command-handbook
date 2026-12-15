# `print_level`

[简体中文](../../zh/commands/print_level.md)

Group combinational outputs by depth, locate the deepest output or inspect the logic cone of one node.

![Does 66.7% mean two outputs end at level 5? After strash on pilot, the percentage adds up all outputs at or below the given level. The -o listing follows the original port order.](../figures/print_level.svg)

## When to use

Use this when [`print_stats`](print_stats.md) gives the maximum depth and you want to know how many outputs approach it. Use [`print_io`](print_io.md) to associate indices with ports.

With `abc.rc` loaded, `pl` is short for `print_level`.

## Quick start

```abc
read examples/pilot.blif
strash
print_level
```

One output ends at each of levels 4, 5 and 7. The percentages accumulate. At level 5, 66.7% means two of the three outputs finish within five levels.

```abc
read examples/pilot.blif
strash
print_level -o
```

In `0=7 1=5 2=4` the left side is the combinational output index and the right side is depth. Output 0, `match`, is deepest. Track it across [`balance`](balance.md).

## How it works

In an AND-inverter graph (AIG), inputs start at level 0. Each AND adds one to the greater fanin level. Complemented edges add no levels. The example’s eight-input AND chain takes seven stages and accounts for the last histogram entry. Combinational outputs include primary outputs and register inputs. With standard-cell bindings, the default profile instead bins library delays into 12 intervals.

## Options

`print_level [-npovh] [node]`

| Option | Initial value | Effect |
| --- | --- | --- |
| `-n` | off | List nodes at each level. |
| `-o` | off | Print levels by combinational output index. Takes priority over `-n`. |
| `-p` | on | Toggle the profile. Specifying once disables it and requires a structurally hashed AIG. |
| `-v` | off | Show per-output names and cone details with the profile disabled, typically with `-p`. |
| `-h` | — | Print usage. |

## Pitfalls

- The name is optional. A named node takes precedence and may show sizes of its maximum fanout-free cone (MFFC) and full fanin cone.
- `-p` alone disables the profile without enabling verbose output and can print nothing. Use `-o` alone for indices and levels.

## Source and further reading

- [Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L102) · [`Abc_CommandPrintLevel`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L703-L785)
- [`Abc_NtkPrintLevel`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcPrint.c#L1254-L1368) Choose individual levels, level groups or delay bins.
- [`Abc_NodePrintLevel`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcPrint.c#L1381-L1411) Inspect the driver and its logic cone.
