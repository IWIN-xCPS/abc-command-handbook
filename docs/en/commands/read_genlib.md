# `read_genlib`

[简体中文](../../zh/commands/read_genlib.md)

Load gate functions, areas and pin delays from a GENLIB file for standard-cell mapping.

![teaching.genlib → Read GATE and PIN records → Three inputs, one pin model · AND3 has area 2. PIN * describes all three inputs in a single record. The teaching library loads 11 gates.](../figures/read_genlib.svg)

## When to use

Choose a target library before [`map`](map.md) or [`&nf`](gia-nf.md). Load the design separately with [`read`](read.md) in the same session.

The built-in `read_library` shares this handler. In `abc.rc`, `rlib` expands to `read_library` and `rlibc` to `read_library cadence.genlib`. Supply that library yourself to use the latter.

## Quick start

```abc
read_genlib -v examples/mapping/teaching.genlib
read examples/pilot.blif
strash
map
print_stats
```

The verbose message confirms that 11 gates loaded. Mapping gives area 20.00 and delay 4.90. Next, try limiting the input count.

```abc
read_genlib -v -K 2 examples/mapping/teaching.genlib
read examples/pilot.blif
strash
map
print_stats
```

With `-K 2` all 11 gates still load and the result stays the same. Each multi-input gate in this library has one wildcard `PIN *` record. The filter counts that record once.

## How it works

### Read one cell

In the teaching library, `GATE AND3 2 Y=A*B*C;` gives the name, area of 2 and output function. The next line, `PIN * NONINV 1 9 1.3 0 1.3 0`, supplies one model for all inputs. It specifies phase, input load, maximum load and a fixed delay and load coefficient for each of rise and fall. Both fixed delays are 1.3 and both load coefficients are zero.

The parser reads gates, filters by pin record count and exclusion list, then prepares functions. After optional renaming and delay adjustment, the command replaces the session’s primary library and frees the dependent supergate library. It separately prepares a library for AMAP from the file.

## Options

`read_genlib [-W d] [-E file] [-K n] [-nvh] library.genlib`

| Option | Initial value | Effect |
| --- | --- | --- |
| `-W` | 0 | Add a positive floating-point offset to the primary library’s fixed rise and fall delays. |
| `-E` | none | Read gate names to exclude from a file. |
| `-K` | 0 | Cap pin records per gate. Zero disables the cap. |
| `-n` | off | Replace gate and pin names with short names. |
| `-v` | off | Report loading and the primary gate count. |
| `-h` | — | Print usage despite its description as a verbosity switch. |

## Pitfalls

- For a strict fanin cap, use a separate `PIN` record per pin or exclude named gates with `-E`. A missing `-K` argument triggers a filename diagnostic even though it takes an integer.
- Save mapped results before replacing the library. The separately read AMAP library need not reflect primary-library filters or delay adjustments.

## Source and further reading

- [Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mio.c#L202) · [`Mio_CommandReadGenlib`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mio.c#L393-L516)
- [`Mio_LibraryReadInternal`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mioRead.c#L233-L304) Filter gates by pin record count.
- [`Mio_LibraryShiftDelay`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mioUtils.c#L1230-L1243) Adjust fixed delays.
- [`Mio_UpdateGenlib`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mio.c#L243-L259) Replace the library and release old data.
