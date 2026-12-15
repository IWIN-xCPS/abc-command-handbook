# `dsec`

[简体中文](../../zh/commands/dsec.md)

Check whether two registered designs, starting in their respective initial states, produce matching outputs cycle by cycle for the same inputs.

![Shared input sequence → Track reachable state pairs → Look for an output mismatch · The designs may encode states differently. One reachable disagreement disproves equivalence even if every earlier output matched.](../figures/dsec.svg)

## When to use

After sequential optimization or retiming, internal states may correspond differently. Use `dsec` to check observable behavior. For combinational comparison see [`cec`](cec.md), and for a safety property on one design see [`pdr`](pdr.md).

## Quick start

```abc
read examples/flows/safe.blif
strash
write_aiger -s design.aig
dsec examples/flows/safe.blif design.aig
```

Use [`write_aiger`](write_aiger.md) to save a named sequential AIG. Comparing the original BLIF with the export gives `Networks are equivalent.`.

```abc
dsec -F 4 examples/flows/safe.blif examples/flows/bug.blif
```

Both designs have `en` and `bad`, yet the result is `NOT EQUIVALENT after simulation`. Drive `en=1` for two cycles. The interlock follows `00 → 10 → 10` and the pipeline `00 → 10 → 11`. At frame 2 their `bad` outputs are 0 and 1.

## How it works

### Compare reachable state pairs

ABC builds a sequential [`miter`](miter.md). The designs share external inputs while updating separate state bits. Any differing output pair drives the miter high. One such trace disproves equivalence.

When structural hashing is inconclusive, `Fra_FraigSec` can use simulation, register correspondence and logic reduction. Induction checks a candidate relation over the initial cycles, then asks if it must persist for one more step after holding for consecutive cycles. The main loop increases the induction depth as `1,2,4,…`.

## Options

`dsec [-F num] [-T num] [-armfncvwh] [file1 [file2]]`. Each toggle reverses its setting.

| Argument | Default | Effect |
| --- | --- | --- |
| `file1 file2` | Auto | With no files compare the current network and its spec. One file is compared with the current network. Two files are compared directly. |
| `-F` | 4 | Induction depth limit. |
| `-T` | 0 | Approximate time limit in seconds. Zero is unlimited. |
| `-a` | Off | Enable phase abstraction. |
| `-r` | On | Retime forward at the start. |
| `-m` | On | Retime to minimize registers. |
| `-f` | On | Use FRAIG internally to merge proven equivalents. |
| `-n` | Off | Ignore names and align by position. |
| `-c` | On | Check netlists while reading. |
| `-v` | Off | Report progress by stage. |
| `-w` | Off | Report additional statistics. |
| `-h` | — | Print usage. |

## Pitfalls

- Both designs need registers. Check initialization, input pairing and output latency. A one-cycle shift can cause a mismatch.
- `-F 4` caps induction depth. Simulation may examine longer traces. An undecided result gives no equivalence guarantee at the attempted depth.

## Source and further reading

- [Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L109) · `abcVerify.c`
- [Options and register preconditions](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L397-L524) · `abcVerify.c`
- [Operand selection](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abc/abcUtil.c#L1532-L1622) · `abcUtil.c`
- [Building the sequential miter](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcDar.c#L3183-L3255) · `abcDar.c`
- [Defaults](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/fra/fraSec.c#L52-L83) · `fraSec.c`
- [Preprocessing and simulation](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/fra/fraSec.c#L118-L251) · `fraSec.c`
- [Retiming and increasing induction depth](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/fra/fraSec.c#L325-L489) · `fraSec.c`
