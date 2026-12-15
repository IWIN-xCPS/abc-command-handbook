# `%ufar`

[简体中文](../../zh/commands/word-ufar.md)

Run UFAR verification with uninterpreted functions on a loaded word-level design. An empty workspace returns before option parsing.

![Start from a multiplier → Abstract it as z = f(x,y) → Require equal results · The abstract function preserves equal results on equal arguments. A candidate counterexample may still violate the actual multiplication rule.](../figures/word-ufar.svg)

## When to use

Before running the example · [`%read`](word-read.md)

## Quick start

```abc
%read examples/lab/products.v
%ufar --timeout 3
```

Example output

```text
products : i/o =     12/      1  and =     227  lev =   20 (  20.00)  mem = 0.00 MB
CEX:1100:a@0
CEX:0110:b@0
CEX:0000:c@0
UIF_PROVE : Falsified by UIF (SAT).
UIF_PROVE : Time = 0.070221 sec
```

## How it works

An uninterpreted function retains the rule that equal inputs yield equal outputs. Refinement can restore concrete bit-level semantics. This example asks whether `a * b` always equals `a * c`. Setting `a = b = 1` and `c = 0` disproves it. `Falsified` means a counterexample was found. The default pairs the outputs for comparison. Passing `--miter` turns this off. To inspect multiplier counts, reload the design and run `%ufar --miter --crossstats`. Each cone has one multiplier.

Word-level circuits retain operations such as add and compare along with their widths. Bit-blasting expands each word into Boolean signals.

## Options

```text
%ufar
```

Load a word-level design first. Options such as `--timeout 3` take a separate argument. Toggles invert the initial setting.

| Flag | Effect | Reported default |
| --- | --- | --- |
| `--adder` | Include adders among the operators to abstract | no |
| `--allwb` | Start with concrete logic for all operators and skip initial abstraction | no |
| `--cbawb` | Use counterexamples to select operators to make concrete | no |
| `--cexmin` | Minimize counterexamples | yes |
| `--crossonly` | Restrict uninterpreted function pairs to opposite sides of the miter | no |
| `--crossstats` | Count multipliers in each cone and their intersection, then exit. Requires two outputs | no |
| `--dump str` | Name the output design file | none |
| `--dump-abs str` | Name the abstract design output | none |
| `--dump-first-aig str` | Write the first bit-blasted AIG and exit | none |
| `--dump-log str` | Write a status log to the specified file | none |
| `--dump_states str` | Name the state output file | none |
| `--exp int` | Select an experimental mode | -1 |
| `--grey` | Enable grey-box constraints | no |
| `--grey2 float` | Set the grey-box threshold | 0.000000 |
| `--initallpairs num` | Seed all compatible pairs up to this operator count. Zero disables seeding | 0 |
| `--initnear num` | Seed pairs among up to this many multipliers nearest the outputs | 0 |
| `--lazysim` | Select function pairs using simulation | yes |
| `--miter` | Toggle construction of a comparison miter. Passing this flag disables the default comparison | yes |
| `--norm` | Normalize data types | yes |
| `--onewb int` | Select a strategy for making one operator concrete at a time | -1 |
| `--pba_uif` | Refine function pairs using proof information | no |
| `--pbacex` | Combine proof information with counterexamples | no |
| `--pbasim` | Combine proof information with simulation | no |
| `--profile` | Report time spent by stage | no |
| `--read_states str` | Read states from a file | none |
| `--satmin` | Use SAT minimization during proof-based abstraction | no |
| `--seq num` | Set the number of look-back frames. Zero disables sequential UIF | 0 |
| `--sim str` | Supply the simulation configuration | none |
| `--syn` | Enable simple logic synthesis | no |
| `--timeout num` | Set the timeout in seconds | 65536 |
| `--under num` | Try an under-approximation of the specified size | -1 |
| `-v num` | Set the verbosity level | 0 |

## Pitfalls

Check sign extension, truncation and bit order. Ordinary network statistics do not track a separate word-level design.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/ufar/UfarCmd.cpp#L308) · [`Abc_CommandProveUsingUif`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/ufar/UfarCmd.cpp#L519) · [Option parser](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/ufar/UfarCmd.cpp#L157) · [Option handling](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/ufar/UfarCmd.cpp#L192)

Symbols in the handler · [`Wlc_AbcGetNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/ufar/UfarCmd.cpp#L522) · [`Ufar_AddOptions`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/ufar/UfarCmd.cpp#L534) · [`Ufar_ApplyOptions`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/ufar/UfarCmd.cpp#L541) · [`Ufar_GetStatusName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/ufar/UfarCmd.cpp#L548) · [`Wlc_NtkPoNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/ufar/UfarCmd.cpp#L559)

[`%read`](word-read.md) · [`%ps`](word-ps.md) · [`&ps`](gia-ps.md) · [Glossary](../glossary.md)
