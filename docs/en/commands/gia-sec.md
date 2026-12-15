# `&sec`

[简体中文](../../zh/commands/gia-sec.md)

Compare two single-clock HDL designs or check an existing miter with -m.

![Two single-clock designs → Compare outputs over time → Proof or failing trace](../figures/gia-sec.svg)

## When to use

Confirm the known initial bits first.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
&sec left.v right.v
```

## How it works

Paired outputs form a sequential difference target. Reset edges and initial bits determine admissible traces.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
&sec [-M top] [-D define]... [-F extra.v] [-T seconds] [-O trace.txt] [-W trace.vcd] [-R pin=0|1]... [-N edges] [-zpumxvwh] a.v [b.v]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-M name` | Source · Select the top module | — |
| `-D define` | Source · Add a macro definition, repeatable | — |
| `-F file` | Source · Add a Verilog source file | — |
| `-T` | is a solver budget in whole seconds, excluding import/extraction (not a hard process timeout) | — |
| `-O` | saves the complete input/output/register trace to a new file (never overwrites) | — |
| `-W` | saves a sampled-cycle VCD on a validated mismatch to a new file | — |
| `-z` | assumes zero only for unspecified initial bits; reset remains a free input | — |
| `-v` | prints state correspondence details and a bounded input/output/register trace | — |
| `-w` | enables solver phase messages and backend progress/statistics; may be combined with -v | — |
| `-h` | Show usage | — |
| `-R` | asserts scalar reset pins for -N edges (default 1), then holds them deasserted | — |
| `-N num` | Source · Set the number of reset edges | — |
| `-p` | with -R assumes matching source state (simple identifiers and compatible packed layouts) | — |
| `-u` | with -p permits independent unmatched bits; ambiguous identities still refuse | — |
| `-m` | Source · Read one HDL miter. Repeating this flag still selects one file | — |
| `-x` | with -m compares exactly two equal-width output words bitwise before proof | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1119) · [`Sn_CommandSec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snSec.c#L1333)

Symbols in the handler · [`Sn_IsHdlFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snSec.c#L1397) · [`Sn_ReadVerifyHdl`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snSec.c#L1418) · [`Sn_DesignExtractSeqGiaOptions`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snSec.c#L1421) · [`Sn_SecPairOutputWords`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snSec.c#L1427) · [`Sn_SecZeroReference`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snSec.c#L1431)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [Glossary](../glossary.md)
