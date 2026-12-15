# `&muxprep`

[简体中文](../../zh/commands/gia-muxprep.md)

Prepare decoded mux trees, priority chains and comparisons for mapping while guarding AIG depth.

![Decoders and mux chains → Reshape within AIG depth → Prepare mapping candidates](../figures/gia-muxprep.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&muxprep -v
&ps
```

Example output

```text
&muxprep: decoded   groups = 0  trees = 0  skipped = 0  ANDs = 20 -> 20  skipped
&muxprep: priority  groups = 0  trees = 0  skipped = 0  ANDs = 20 -> 20  skipped
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
```

## How it works

The log’s `priority groups = 0` means the pass found no eligible priority group. It skipped rebuilding that stage and kept all 20 ANDs.

GIA stores an AND graph compactly by object index. Most `&` commands work on this separate object, alongside ABC’s ordinary network.

## Options

```text
&muxprep [-KWG <num>] [-d | -p | -wtc] [-r | -l] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K <num>` | maximum number of address variables (1 to 20) | 20 |
| `-W <num>` | minimum number of lanes sharing priority controls | 8 |
| `-G <num>` | minimum AND reduction for decoding in percent (0 to 100) | 2 |
| `-d` | try decoded MUX trees only | — |
| `-p` | try priority chains only | — |
| `-w` | toggle sharing data windows with up to 10 controls | yes |
| `-t` | toggle the additional priority-chain pass | yes |
| `-c` | toggle comparison rewriting | yes |
| `-r` | try only ripple comparisons | — |
| `-l` | try only balanced comparisons | — |
| `-v` | toggle printing transformation statistics | no |
| `-h` | print the command usage | — |

## Pitfalls

Inspect changes with `&ps`. Before continuing with ordinary commands, check whether `&put` is needed to transfer the result.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L153) · [`Abc_CommandAbc9MuxPrep`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3354)

Symbols in the handler · [`Gia_ManMuxPrep`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3400)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
