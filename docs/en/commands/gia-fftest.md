# `&fftest`

[简体中文](../../zh/commands/gia-fftest.md)

Generate or check distinguishing test patterns for a selected fault model. Stuck-at and sequential delay faults use separate models.

![Fault model → Compare faulty and good runs → Find distinguishing vectors](../figures/gia-fftest.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read examples/pilot.blif
strash
&get
&fftest -A 2 patterns.txt
```

## How it works

`-A 2` checks whether a signal stuck at 0 or 1 can cause an observable output difference. The trailing `patterns.txt` is opened for reading, so prepare the test vectors first.

Simulation propagates patterns through the logic and samples outputs. Bit-parallel simulation processes several patterns in a machine word.

## Options

```text
&fftest [-ATNK num] [-kbsfcdeunvh] <file> [-GF file] [-S str]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-A num` | selects fault model for all gates | 0 |
| `-T num` | specifies approximate runtime limit in seconds | 0 |
| `-N num` | specifies iteration to check for fixed parameters | 0 |
| `-K num` | specifies cardinality constraint (num > 0) | unused |
| `-S str` | (optional) string representing the fault model | — |
| `-G file` | (optional) file name with the golden model | — |
| `-F file` | (optional) file name with the fault model in BLIF format | — |
| `-k` | toggles non-strict cardinality (n <= K, instead of n == K) | no |
| `-b` | toggles testing for single faults (the same as "-K 1") | no |
| `-s` | toggles starting with the all-0 and all-1 patterns | no |
| `-f` | toggles faults at flop inputs only with "-A 1" and "-S str" | no |
| `-c` | toggles checking if there are untestable faults | no |
| `-d` | toggles dumping test patterns into file "&lt;file>_tests.txt" | no |
| `-e` | toggles dumping test pattern pairs (delay faults only) | no |
| `-u` | toggles dumping untestable faults into "&lt;file>_untest.txt" | no |
| `-n` | toggles dumping faults not detected by a given test set | no |
| `-v` | toggles printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Record pattern count, seed and frame count. A finite sample with no discrepancy still calls for formal checking.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L120) · [`Abc_CommandAbc9FFTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2976)

Symbols in the handler · [`Gia_ParFfSetDefault`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2978) · [`Gia_ManFaultTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2979) · [`Extra_FileNameExtension`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L3100) · [`Gia_DeriveFormula`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L3102) · [`Io_Read`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L3103)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
