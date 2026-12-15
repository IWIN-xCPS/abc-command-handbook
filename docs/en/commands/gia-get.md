# `&get`

[简体中文](../../zh/commands/gia-get.md)

Convert the current ABC network into the GIA workspace used by `&` commands, replacing the graph there.

![Did &get replace the original network? Both reports describe pilot after one &get. The original network keeps its SOP nodes. The copy in GIA uses two-input ANDs and edge inversions.](../figures/gia-get.svg)

## When to use

Use `&get` between a normal [`read`](read.md) and [`&b`](gia-b.md) or [`&if`](gia-if.md). Prefer `&get -n` if you plan to match ports by name later. To load AIGER directly into GIA, use [`&read`](gia-read.md).

## Quick start

```abc
read examples/pilot.blif
&get
&ps -x
print_stats
```

[`&ps`](gia-ps.md) reports 20 ANDs, then [`print_stats`](print_stats.md) reports 14 logic nodes. Both workspaces remain accessible with different representations.

```abc
read examples/pilot.blif
strash
dch
&get -s
&ps -x
```

The `ch = 6` field shows that six alternatives from [`dch`](dch.md) reached GIA as sibling links for `&if`.

## How it works

By default a temporary structurally hashed graph lets ANDs with identical inputs and polarity share logic. An existing AND-inverter graph (AIG) takes a direct conversion path. The default logic-network path also normalizes register initial values to zero. Unknown initial states may require extra logic.

Combinational inputs (CIs) include primary inputs and register outputs. Combinational outputs (COs) include primary outputs and register inputs. `-n` collects these names from the current network. `-r` takes names from the previous GIA and applies them by position.

## Options

`&get [-cmnrvsh]`

### Common options

| Option | Initial value | Effect |
| --- | --- | --- |
| `-n` | off | Save CI and CO names from the current network. |
| `-s` | off | Encode choices in an existing AIG as sibling links. |
| `-h` | — | Print usage. |

### Advanced options

| Option | Initial value | Effect |
| --- | --- | --- |
| `-r` | off | Reuse previous GIA names. Both CI and CO counts must match. |
| `-m` | off | Record node boundaries when converting a logic network. |
| `-c` | off | Use a simple GIA for a logic network, bypassing the mapping table used by `-m`. |
| `-v` | off | Request details during initialization normalization. |

## Pitfalls

- Ignore the extra `<file>` in the usage text. The command reads the current network.
- `-r` checks counts only. A reordered interface can attach old names to the wrong signals.
- `-c` and `-m` convert node functions in the original logic network in place. Retaining boundaries does not guarantee original library cell identities. Use [`&put`](gia-put.md) to bring results back.

## Source and further reading

- [Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L82) · [`Abc_CommandAbc9Get`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L901-L1039)
- [`Abc_NtkAigToGia`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abc/abcFunc.c#L1050-L1119) Build a GIA node by node and optionally record mapping boundaries.
- [`Abc_NtkToDarChoices`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcDar.c#L361-L400) Translate an AIG with choices.
