# `@blast`

[简体中文](../../zh/commands/sn-blast.md)

Flatten a selected SN module into a GIA. Check the extraction boundary with `@status` before reinserting optimized logic.

![Selected SN module → Extract at its boundary → Flat GIA](../figures/sn-blast.svg)

## When to use

Before running the example · [`@read`](sn-read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
@read design.sn
@blast -c
@status
```

## How it works

Use `-c` for reinsertion, keeping state boundaries in SN while extracting combinational logic. The `-q` mode derives state actions and triggers for proofs and cannot supply an `@put` result.

An HDL frontend resolves modules, instances and parameters for a selected top level. Instance paths distinguish copies of the same module.

## Options

```text
@blast [-M module] [-ctdbrpfaqNuzvh] [-R pin=0,pin=1] [-E reset|asserted]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-M name` | select the module replaced by a later @put | current top |
| `-A mem or mul` | Source · Cut memories or multipliers and enable verification mode | — |
| `-B name` | Source · Specify a module name | — |
| `-I path` | Source · Specify an instance path | — |
| `-V` | verification extraction, retaining raw state polarity; implied by -A/-B/-I | — |
| `-R list` | constrain scalar inputs constantly; async controls inactive unless -E asserted | — |
| `-E mode` | complementary reset-action or asserted-reset proof view (with -q) | — |
| `-N` | pair states by instance/register identity, not index (with -a) | — |
| `-a` | checked closed single-clock analysis; refuses unsupported cuts/domains | — |
| `-q` | named state-action/trigger proof signature, including plain latches; | — |
| `-z` | explicitly assume zero for unspecified state (analysis only, with -a) | — |
| `-u` | allow named opaque macro cuts (with -a or -q); model is explicitly conditional | — |
| `-c` | use combinational AIG mode | — |
| `-t` | ordinary mode: sampled transition relation; with -a: checked free-state relation | — |
| `-d` | toggle delay-oriented comparator blasting | enabled |
| `-b` | toggle arrival-driven Booth multiplier blasting | Baugh-Wooley |
| `-r` | toggle ripple-carry adders | Brent-Kung; profile-driven for multipliers |
| `-p` | expand mapped memory, DSP, and carry primitives for verification | — |
| `-f` | keep Liberty flip-flop cells as opaque boundaries (enables @put after mapping) | — |
| `-v` | print bit-blasting statistics; analysis modes also print per-bit identity/phase | — |
| `-h` | print the command usage | — |

## Pitfalls

Check top level, defines and source order. Frontend support depends on build settings and installed dependencies.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1137) · [`Sn_CommandBlast`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L2370)

Symbols in the handler · [`Sn_CommandBlastCuts`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L2478) · [`Sn_CommandCheckDesign`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L2491) · [`Sn_AbcGetMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L2493) · [`Sn_CommandClockBlast`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L2509) · [`Sn_DesignToGia`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L2512)

[`@read`](sn-read.md) · [`&ps`](gia-ps.md) · [Glossary](../glossary.md)
