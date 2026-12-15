# `read`

[简体中文](../../zh/commands/read.md)

Load a circuit with the reader selected by its file extension. A normal read replaces the current network. To copy the example into ABC9’s `&` workspace, use `strash` followed by `&get`. Direct import with `-g` requires a compatible netlist.

![pilot.blif → Dispatch by suffix → Current network · In the default workspace, print_stats shows 10 inputs, 3 outputs and no latches. For this BLIF, run strash and then &get to copy it into GIA.](../figures/read.svg)

## When to use

Start here for BLIF, BENCH, AIGER or structural Verilog that ABC supports. Check the ports and register count before optimizing. The standard `abc.rc` defines `r` as shorthand for `read`.

## Quick start

**Load a regular network.** Start ABC in the handbook root and run these commands.

```abc
read examples/pilot.blif
print_stats
```

The sample reports `i/o = 10/3` and `lat = 0`, meaning 10 inputs, 3 outputs and no latches. To run [`rewrite`](rewrite.md) next, first use [`strash`](strash.md) to build an AND-inverter graph (AIG).

**Take ordinary BLIF into ABC9.** Read and convert in the regular workspace, then copy the result with `&get`.

```abc
read examples/pilot.blif
strash
&get
&ps
```

Here `&ps` reports the GIA, ABC9’s array-based AIG. The ordinary `print_stats` command still queries the regular workspace. The networks can change independently.

## How it works

ABC selects the parser by filename suffix. For instance, `.blif` yields a netlist. The regular path flattens hierarchy as needed and converts that netlist to a logic network. An `.aig` file can yield an AIG directly. A successful regular circuit read replaces the current network and clears the old verification status. The `-g` path uses a separate netlist flattener.

### Relate a source line to the statistics

In `examples/pilot.blif`, the line `11 1` after `.names a b ab` makes `ab` true exactly when both inputs are true. Follow the file up to `match`. You can count seven AND gates in series from `a` to `match`. This is one concrete path behind `lev = 7` in the first example. Logic levels alone cannot give delay in nanoseconds.

The first example shows `nd = 14` and the converted network in the second shows `and = 20`. One BLIF node can represent a function such as a three-input multiplexer. An AIG decomposes it into two-input AND nodes and complemented edges. Compare optimization metrics in the same representation. To check functionality, compare with the original file using [`cec`](cec.md).

### When to select a reader explicitly

- [`read_blif`](read_blif.md) with `-a` builds an AIG directly from simple flat BLIF.
- [`read_aiger`](read_aiger.md) recovers the graph from binary AIGER. Check register initialization and port names after loading.
- [`read_verilog`](read_verilog.md) handles supported structural netlists. If there are several candidate top modules, check which one the reader selected.

## Options

Use `read [-mcbgh] <file>`. Each occurrence of a toggle reverses its setting.

| Argument | Default | Effect |
| --- | --- | --- |
| `<file>` | Required | One path. Common suffixes include `.blif`, `.bench`, `.aig` and `.v`. |
| `-m` | Off | Read mapped Verilog. The regular path requires a matching gate library to be loaded. |
| `-c` | On | Toggle read-time checks. Specifying it once disables them. |
| `-b` | Off | Represent hierarchy boundaries with barrier buffers on the regular netlist path. |
| `-g` | Off | Flatten a netlist into the `&` workspace. This path bypasses the `-b` conversion step. |
| `-h` | — | Print usage. |

## Pitfalls

- **Statistics still appear after a failed read.** Some errors return 0 and leave the old network in place. Check the log, network name and port counts.
- **Suffixes select actions.** Use lowercase extensions. ABC forwards `.lib` to `read_lib` and both `.c` and `.script` to the script alias `so`. Paths such as `run.s` trigger `source -x`. Read only trusted files.
- **Use `-g` only for compatible netlists.** The flattener expects a combinational netlist with local node functions already in AIG form. Ordinary BLIF and `.aig` inputs may trigger assertions. Prefer the `&get` flow above.
- In this revision, `read -h` displays the state of `-b` for `-g`. Both toggles start off and the parser handles them independently.

## Source and further reading

- [Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L122) · [Options, dispatch and workspace updates](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L212-L338)
- [Extensions and readers](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioUtil.c#L47-L177) · [Regular network conversion](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioUtil.c#L241-L306)
- [GIA flattener](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abc/abcHieGia.c#L356-L474) · [Local function requirement](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abc/abcHieGia.c#L57-L75)
