# `bmc`

[简体中文](../../zh/commands/bmc.md)

Unroll a sequential circuit for a specified number of frames and use SAT to find a bad output within that horizon.

![Frame 0 · qr = 00 → Frame 1 · qr = 10 → Frame 2 · qr = 11 · In the example q takes en and r takes the old q. Two high inputs make q∧r true in frame 2. A shorter clean prefix cannot prove safety.](../figures/bmc.svg)

## When to use

Use bounded model checking (BMC) for a short counterexample when a bug may appear soon after reset. For an unbounded safety proof, see [`pdr`](pdr.md).

## Quick start

```abc
read examples/flows/bug.blif
strash
bmc -F 2 -v
print_status
```

`Time-frames (2)` and the detailed log show that only frames 0 and 1 were checked. The result is `Status = -1`. The closing message `No output asserted in 3 frames` overcounts by one. The next run illustrates the discrepancy.

```abc
read examples/flows/bug.blif
strash
bmc -F 3
print_status
```

One more frame gives `Status = 0`. The `CEX` field `Frame = 2` identifies the newly included third sample.

## How it works

### Unroll the pipeline by hand

Registers `q,r` start at 0. Their updates are `q⁺ = en` and `r⁺ = q`. The output is `bad = q ∧ r`. Give each cycle its own input variable and substitute forward.

Frame 0 has `00` and frame 1 has `(en₀,0)`. Both give constant zero for `bad`. Frame 2 has `(en₁,en₀)`, so driving 1 in the first two cycles triggers the bug.

### Why the summary says three frames

`Saig_ManBmcSimple` constructs the unrolled AIG up front, encodes it as CNF, and checks each output as a SAT assumption. After a complete prefix with no witness, it retains the frame count. A witness instead records a zero-based frame index. The wrapper `Abc_NtkDarBmc` adds 1 in the undecided message, producing 3 in the first example.

## Options

`bmc [-F num] [-N num] [-C num] [-G num] [-D num] [-L file] [-rsvh]`. Each toggle reverses its setting.

| Argument | Default | Effect |
| --- | --- | --- |
| `-F` | 20 | Requested frame count, starting at frame 0. |
| `-N` | 100000 | Unrolled node budget. It can reduce the actual horizon. Zero disables it. |
| `-C` | 0 | Conflict budget per output query. Zero is unlimited. |
| `-G` | 0 | Parses a total conflict budget unused by the static unroller. |
| `-D` | 1000 | Parses a node increment unused by the static unroller. |
| `-L` | None | Result log filename. |
| `-r` | Off | Rewrite the unrolled AIG. |
| `-s` | Off | Use the Satoko solver. |
| `-v` | Off | Show actual unrolling size and per-frame progress. |
| `-h` | — | Print usage. |

## Pitfalls

- Use an AIG with registers. Check `lat` and initialization before reading frame indices. Batch mode skips already solved problems.
- The help synopsis lists `-c`, which the parser rejects. It omits `-G` and `-D`, and the CLI cannot select the older branch that would use them.
- A clean finite prefix cannot establish safety forever. Node or conflict budgets may stop exploration early.

## Source and further reading

- [Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L113) · `abcVerify.c`
- [Options, preconditions and status](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L1030-L1196) · `abcVerify.c`
- [Dispatch and frame reporting](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcDar.c#L2558-L2619) · `abcDar.c`
- [Static unrolling and CNF generation](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcBmc.c#L207-L263) · `bmcBmc.c`
- [Output assumptions and witness index](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcBmc.c#L292-L368) · `bmcBmc.c`

- [Symbolic Model Checking without BDDs](https://www.cs.cmu.edu/~emc/15-820A/reading/biere99symbolic.pdf) develops bounded model checking using finite paths and SAT formulas.
