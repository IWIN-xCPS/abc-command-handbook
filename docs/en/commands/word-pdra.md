# `%pdra`

[简体中文](../../zh/commands/word-pdra.md)

Combine word-level abstraction with property-directed reachability. Identify the property output before selecting operators to abstract.

![Property output → Abstract operators → PDR reachability check](../figures/word-pdra.svg)

## When to use

Before running the example · [`%read`](word-read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
%read property.v
%pdra -M 16
```

## How it works

PDR uses inductive clauses to exclude bad states. Recheck traces at the original widths when abstraction relaxes constraints.

Word-level circuits retain operations such as add and compare along with their widths. Bit-blasting expands each word into Boolean signals.

## Options

```text
%pdra [-AMXFIL num] [-abrcdilpqmxstuvwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-A num` | minimum bit-width of an adder/subtractor to abstract | 1000000000 |
| `-M num` | minimum bit-width of a multiplier to abstract | 1000000000 |
| `-X num` | minimum bit-width of a MUX operator to abstract | 1000000000 |
| `-F num` | minimum bit-width of a flip-flop to abstract | 1000000000 |
| `-I num` | maximum number of CEGAR iterations | 1000 |
| `-L num` | maximum number of each type of signals | 1000000000 |
| `-a` | toggle running pdr with -nct | no |
| `-b` | toggle using proof-based refinement | no |
| `-r` | toggle using both cex-based and proof-based refinement | yes |
| `-c` | toggle checking clauses in the reloaded trace | yes |
| `-d` | toggle using another way of creating abstractions | no |
| `-i` | toggle using PPI values in proof-based refinement | no |
| `-l` | toggle loading previous PDR traces | yes |
| `-p` | toggle pushing clauses in the reloaded trace | no |
| `-q` | toggle running bmc3 in parallel for CEX | no |
| `-m` | toggle refining the whole MFFC of a PPI | yes |
| `-s` | toggle shrinking abstractions with BMC | no |
| `-t` | toggle restarting pdr from scratch after shrinking abstractions with BMC | no |
| `-u` | toggle checking combinationally unsat | no |
| `-x` | toggle XORing outputs of word-level miter | yes |
| `-v` | toggle printing verbose information | no |
| `-w` | toggle printing verbose PDR output | no |
| `-h` | print the command usage | — |

## Pitfalls

Check sign extension, truncation and bit order. Ordinary network statistics do not track a separate word-level design.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L87) · [`Abc_CommandPdrAbs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L626)

Symbols in the handler · [`Wlc_AbcGetNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L628) · [`Wlc_ManSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L631) · [`Abc_CommandCone`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L759) · [`Wlc_NtkPdrAbs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L762)

[`%read`](word-read.md) · [`%ps`](word-ps.md) · [`&ps`](gia-ps.md) · [Glossary](../glossary.md)
