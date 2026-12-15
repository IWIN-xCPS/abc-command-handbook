# `&write`

[简体中文](../../zh/commands/gia-write.md)

Write the current GIA to a file in AIGER by default, with Verilog, MiniAIG and MiniLUT alternatives.

![Current GIA → Encode as AIGER with -s → compact.aig · The -s flag omits the timestamp. Reading compact.aig back into GIA preserves 20 ANDs and 7 levels for pilot.blif.](../figures/gia-write.svg)

## When to use

Save a result from `&` commands directly without [`&put`](gia-put.md). Choose Verilog to inspect structure. These examples write files in the working directory. Avoid existing files with the same names.

## Quick start

```abc
read examples/pilot.blif
strash
&get -n
&write -s compact.aig
&read compact.aig
&ps -x
```

`compact.aig` omits the timestamp. After [`&read`](gia-read.md), the graph still has 20 ANDs and 7 levels.

```abc
read examples/pilot.blif
strash
&get -n
&write -p -a demo.v
&ps -x
```

Inspect `demo.v` for `module pilot` and `assign` statements. `&ps` reports only the in-memory graph. Check the file itself to confirm the write.

## How it works

The normal AIGER path expands a native XOR into three consecutive private AND nodes. For example, OR together `x·¬y` and `¬x·y` to get `x⊕y`. The OR uses one AND with complemented edges. `&read -x` can recover this arrangement. The Verilog path chooses gate instances or continuous assignments.

## Options

`&write [-upqicabmlnrsvh] file`

### Common options

| Option | Initial value | Effect |
| --- | --- | --- |
| `-p` | off | Write Verilog using AND and NOT gates by default. |
| `-a` | off | Use continuous assignments with `-p`. |
| `-s` | off | Skip the timestamp comment in ordinary AIGER. |
| `-m` | off | Write MiniAIG. |
| `-l` | off | Write MiniLUT. Requires a LUT mapping. |
| `-h` | — | Print usage under the short name `&w`. |

### Advanced options

| Option | Initial value | Effect |
| --- | --- | --- |
| `-u` | off | Expand native XORs and multiplexers, canonicalize structure and write simple AIGER. |
| `-q` | off | Write NAND-based Verilog. |
| `-i` | off | Request an interface module on the `-p` path. |
| `-c` | off | Select the combinational interface writer with `-p`. |
| `-b` | off | Request additional buffers on the regular `-p` path. |
| `-n` | off | Add a newline after the ordinary AIGER comment marker `c`. |
| `-r` | off | Accepted but omitted from help. The Verilog dispatcher ignores this reversal flag. |
| `-v` | off | Request canonicalization details with `-u`. |

## Pitfalls

- The suffix does not select a format. Precedence is `-u`, `-q`, `-p`, `-m`, `-l`, then ordinary AIGER.
- Before `-l`, map with [`&if`](gia-if.md) and check for mapping data with [`&ps`](gia-ps.md). The converter asserts that a mapping exists.

## Source and further reading

- [Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L99) · [`Abc_CommandAbc9Write`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1761-L1884)
- [`Gia_AigerWriteS`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaAiger.c#L2029-L2055) Ordinary output and comment handling.
- [`Gia_ManDumpVerilog`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaMan.c#L1467-L1490) Select a Verilog writer.
- [`Gia_ManToMiniLut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaMini.c#L411-L423) Check for a LUT mapping.

The [AIGER format specification](https://fmv.jku.at/aiger/FORMAT) describes headers, literal encoding and binary AND records.
