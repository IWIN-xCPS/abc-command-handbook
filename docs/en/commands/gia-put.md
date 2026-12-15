# `&put`

[简体中文](../../zh/commands/gia-put.md)

Rebuild and replace ABC’s current network from the GIA so ordinary commands see the result of `&` operations.

![Balanced GIA from &b → Rebuild the ABC network → Inspect with print_stats · With &get -n before &b, pilot.blif retains the output names match, mux and parity after &put.](../figures/gia-put.svg)

## When to use

Run this after [`&b`](gia-b.md), [`&if`](gia-if.md) or [`&nf`](gia-nf.md) to inspect their results with [`print_stats`](print_stats.md). To inspect GIA directly use [`&ps`](gia-ps.md).

## Quick start

```abc
read examples/pilot.blif
strash
&get -n
&b
&put
print_io
print_stats
```

The outputs still read `match`, `mux` and `parity` because [`&get -n`](gia-get.md) saved names. The balanced network has 20 ANDs and 5 levels.

```abc
read examples/pilot.blif
strash
&get -n
&if -K 4
&put -o
print_stats
```

This time there are 7 logic nodes, 24 edges and 3 levels. `-o` allows buffers where outputs need separate drivers. It need not add a stage at every output.

## How it works

The default path depends on the information stored on the GIA.

- Cell mappings reconstruct gates and connections by polarity. Keep the mapping library loaded until conversion finishes.
- Lookup table (LUT) mappings or native multiplexers produce logic nodes. One LUT can cover several ANDs.
- Plain AND-inverter graphs (AIGs) convert directly. Dangling alternatives take a separate choice path.

ABC then restores available interface names, register initial states and boundary timing data, replaces the current network and clears verification status by default.

## Options

`&put [-seiovh]`

| Option | Initial value | Effect |
| --- | --- | --- |
| `-o` | off | Allow buffers to separate combinational outputs during mapped conversion. |
| `-s` | on | Toggle verification status clearing. Specify once to retain the previous status. |
| `-e` | off | Take the register-enable multiplexer extraction path first. |
| `-i` | off | Check for an AND-decomposable polarity of five-input LUTs on the LUT path. |
| `-v` | off | Request details on the LUT path. |
| `-h` | — | Print usage. |

## Pitfalls

- Conversion replaces the previous ordinary network. Save that design first if needed.
- Internal node names do not transfer. Inspect the interface with [`print_io`](print_io.md) before name-based verification.
- Status retained with `-s` can belong to an earlier design.

## Source and further reading

- [Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L83) · [`Abc_CommandAbc9Put`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1052-L1232)
- [`Abc_NtkFromAigPhase`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcDar.c#L597-L644) Rebuild an ordinary AIG.
- [`Abc_NtkFromMappedGia2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcDar.c#L1107-L1118) Select LUT conversion settings.
- [`Abc_NtkFromCellMappedGia`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcDar.c#L1154-L1235) Rebuild the cell-mapped network.
