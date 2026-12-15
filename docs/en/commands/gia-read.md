# `&read`

[简体中文](../../zh/commands/gia-read.md)

Read an AND-inverter graph directly into the GIA workspace, using AIGER by default.

![copy.aig → Decode AIGER into GIA → Check ports with &ps · The pilot.blif round trip preserves 10 inputs and 3 outputs. A MiniAIG file needs -m even if its name ends in .aig.](../figures/gia-read.svg)

## When to use

Load an existing AIGER file directly for a sequence of `&` commands. For ordinary BLIF use [`read`](read.md) then [`&get`](gia-get.md). The examples create their inputs with [`&write`](gia-write.md). Use a working copy with no files of the same names.

## Quick start

```abc
read examples/pilot.blif
strash
&get -n
&write copy.aig
&read copy.aig
&ps -x
```

`&ps` shows that `copy` has 10 inputs, 3 outputs, 20 ANDs and depth 7.

```abc
read examples/pilot.blif
strash
&get -n
&write -m tiny.aig
&read -m tiny.aig
&ps -x
```

This file also ends in `.aig`, yet its format is MiniAIG. Both commands use `-m`. The size of `tiny` matches the previous result.

## How it works

The default reader decodes AIGER inputs, registers, outputs and AND nodes. Structural hashing reuses ANDs with identical inputs and polarities. `-x` skips hashing to keep consecutive three-AND XOR patterns intact, then recovers eligible private patterns as native XORs. On success ABC replaces the GIA. The ordinary current network remains separate.

## Options

`&read [-csxmnlpvh] file`

### Common options

| Option | Initial value | Effect |
| --- | --- | --- |
| `-s` | on | Toggle structural hashing. Specify once to skip it. |
| `-x` | off | Recover private three-AND XOR patterns in AIGER. |
| `-m` | off | Read MiniAIG. |
| `-l` | off | Read MiniLUT. |
| `-h` | — | Print usage under the short name `&r`. |

### Advanced options

| Option | Initial value | Effect |
| --- | --- | --- |
| `-c` | off | Request a simple graph on the AIGER or MiniAIG path. |
| `-n` | off | Import MiniAIG as a set of supergates. |
| `-p` | off | Undocumented simple Verilog parser. Here `-c` requests names. |
| `-v` | off | Request details on the `-n` path. |

## Pitfalls

- Supply exactly one file. If format flags overlap, precedence is `-p`, `-m`, `-n`, `-l`, then AIGER.
- `-p` supports limited syntax and the code accesses the resulting graph even after a parse failure. Prefer the regular reader for your design format.
- Matching node counts check size only. Verify functional equivalence separately.

## Source and further reading

- [Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L92) · [`Abc_CommandAbc9Read`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L474-L589)
- [`Gia_AigerRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaAiger.c#L1377-L1380) Enter the AIGER reader.
- [`Gia_ManCreateXors`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaMuxes.c#L194-L232) Recognize XOR patterns.
- [`Gia_ManReadMiniAig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaMini.c#L220-L230) Import MiniAIG.
- [`Gia_FileSimpleRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/acb/acbFunc.c#L555-L565) Run the simple lexer and parser.

The [AIGER format specification](https://fmv.jku.at/aiger/FORMAT) describes headers, literal encoding and binary AND records.
