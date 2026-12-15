# `pdr`

[简体中文](../../zh/commands/pdr.md)

Search for an input sequence that drives a bad output high from the initial state, or prove that it stays low for every cycle.

![Two high inputs take the pipeline to bad state 11 while the interlock stays at 10](../figures/pdr.svg)

## When to use

For safety properties such as mutually exclusive grants or a permanently low error flag, expose a violation as an output and build an AIG with [`strash`](strash.md). Use [`bmc`](bmc.md) for bugs within a short horizon. For two sequential implementations, see [`dsec`](dsec.md).

## Quick start

```abc
read examples/flows/safe.blif
strash
pdr -v -d -I proof.pla
print_status
```

The interlock reports `Invariant F[1]`, `Property proved.` and `Status = 1`. One clause over two registers suffices. The flag `-d` requests an invariant dump and `-I` names the file `proof.pla`.

```abc
read examples/flows/bug.blif
strash
pdr
print_status
```

The pipeline gives `Status = 0`. Read `Po = 0` and `Frame = 2` in the `CEX` section. Output 0 fires in frame 2. The earlier `Frames = 1` is a solver progress field.

### Controlled comparison

Start a fresh session with `abc.rc` loaded and run `read examples/flows/bug.blif; strash; bmc -F 2; print_status`. To reproduce each row, substitute the input filename and solver command. Both files are in `examples/flows/`.

| Input | Command | `Status` | Outcome |
| --- | --- | --- | --- |
| `safe.blif` | `pdr` | 1 | Proved safe |
| `bug.blif` | `pdr` | 0 | Violation in frame 2 |
| `bug.blif` | `bmc -F 2` | -1 | Undecided |
| `bug.blif` | `bmc -F 3` | 0 | Violation in frame 2 |

Trace two steps of `bug.blif`. Start at `qr = 00`. Each step loads `en` into q and the old q into r. Two high inputs give `00 → 10 → 11`, first asserting `bad = q ∧ r` in frame 2. The interlock row in the figure is also just one trace. PDR supplies the proof over all input sequences.

The `bmc -F 2` log says `No output asserted in 3 frames.` while `Status = -1` leaves the property undecided. With `-F 3`, the `CEX` field `Frame = 2` agrees with PDR. Try bounded checking for short witnesses. For an unbounded safety proof, look for PDR’s `Property proved.` message.

## How it works

### Check a safety proof by hand

Both circuits have one input `en`, two state bits `qr` initialized to `00`, and a bad output `bad = q ∧ r`. The interlock uses `q⁺ = en ∧ ¬r` and `r⁺ = ¬en ∧ ¬q`. The superscript ⁺ means the next cycle.

Take `J = ¬q ∨ ¬r` as a candidate invariant. It says the two bits cannot both be high. Three checks establish safety by induction over input sequences of arbitrary length.

1. **Initialization.** State `00` satisfies `J`.

2. **Preservation.** To reach `11` next, `q⁺` would require `en=1` and `r⁺` would require `en=0`. This contradiction shows that every state satisfying `J` leads to a state satisfying `J`.

3. **Safety.** `J ∧ bad` has no solution.

Open `proof.pla` from the first run. The line `.ilb q r` sets the bit order. The row `11 1` identifies an excluded state pattern. Negating that cube `q ∧ r` gives the clause `¬q ∨ ¬r`. Treating the row as an allowed state would reverse the proof.

### How the algorithm finds a clause

Property-directed reachability (PDR, also known as IC3) maintains frames `F₀,F₁,…`. Frame `F₀` describes initial states. The clauses of `Fᵢ` cover states reachable in at most i steps. An overestimate can contain extra states, so a bad state in a frame still needs a path back to the initial state.

**Find predecessors.** For a cube `C` to block, ask whether a state in the previous frame can reach it in one step. With transition relation `T(s,u,s′)`, the basic query is `Fᵢ₋₁(s) ∧ T(s,u,s′) ∧ C(s′)`. A model creates a new predecessor to investigate. Continue until a concrete trace emerges or a step is ruled out.

**Generalize and block.** Once a cube can be excluded, try dropping state conditions while preserving the initial-state and inductive checks. With an extra bit `z`, if `11` is impossible regardless of `z`, the cube `110` can expand to `11-`. Its negation blocks two states with a single shorter clause.

**Push forward.** If `Fᵢ(s) ∧ T(s,u,s′) ∧ ¬J(s′)` is unsatisfiable, clause `J` can move into the next frame. Two consecutive frames describing the same safe set give an inductive invariant. Even convergence at `F[1]` can establish safety for all cycles.

### Why the other trace reaches the error

The second design uses `q⁺ = en` and `r⁺ = q`. Drive 1 for two cycles. The states are `00 → 10 → 11`, so `bad=1` first appears in frame 2. Its value is independent of the input in that frame. A result of `Status = -1` is inconclusive, for example after a resource limit. It gives no safety guarantee.

## Options

`pdr [-M num] [-F num] [-C num] [-D num] [-Q num] [-T num] [-H num] [-G num] [-S num] [-L file] [-I file] [-axrmuyfqipdegjonctksvwzhb]`. Each toggle reverses its setting.

Start with `-v`. Add `-T` for a time budget or `-d -I file` to export an invariant. Zero normally leaves time and conflict budgets unlimited.

| Argument | Default | Effect |
| --- | --- | --- |
| `-M` | 300 | Unused variable threshold for recycling a SAT solver. |
| `-F` | 10000 | Frame limit. Zero disables it. |
| `-C` | 0 | Conflict budget per SAT query. |
| `-D` | 0 | Conflict budget during inductive generalization. |
| `-Q` | 0 | Proof obligation threshold for restart. Zero disables it. |
| `-T` | 0 | Overall time limit in seconds. |
| `-H` | 0 | Milliseconds per output with `-a`. Also supplies an overall budget if `-T` is zero. |
| `-G` | 0 | Maximum gap in seconds since the last counterexample. |
| `-S` | 91648253 | SAT solver random seed. |
| `-L` | None | Result log filename. |
| `-I` | Auto | Name the `-d` file. The default appends `_inv.pla` to the design name. |
| `-a` | Off | Continue with other outputs after a counterexample. |
| `-x` | Off | Keep counterexamples in `-a` mode. |
| `-r` | Off | Try a second round of generalization. |
| `-m` | Off | Build a monolithic CNF. |
| `-u` | Off | Use the updated simulation with unknown values (X). |
| `-y` | Off | Prioritize registers by circuit structure. |
| `-f` | Off | Order registers by cost before generalization. |
| `-q` | Off | Restrict the search to shortest counterexamples. |
| `-i` | Off | Start clause pushing at an intermediate frame. |
| `-p` | Off | Reuse proof obligations in the last frame. |
| `-d` | Off | Dump the invariant. The help requires all-zero initialization. |
| `-e` | On | Restrict the dump to variables used by the invariant. |
| `-g` | Off | Skip expensive generalization. |
| `-j` | Off | Use simplified generalization. |
| `-o` | On | Use the property output as an inductive hypothesis. |
| `-n` | On | Skip the down step during generalization. Specify once to enable that step. |
| `-c` | Off | Handle counterexamples to generalization (CTGs) during down. |
| `-t` | Off | Enable abstraction. |
| `-k` | Off | Use simplified abstraction refinement. |
| `-s` | Off | Use GipSAT. The built-in help recommends `-f` with it. |
| `-v` | Off | Show progress by frame. |
| `-w` | Off | Print detailed statistics. |
| `-z` | Off | Suppress reports on solved outputs. |
| `-b` | Off | Combine clause pushing with blocking. The usage synopsis omits this switch. |
| `-h` | — | Print usage. |

## Pitfalls

- Ensure 1 actually means a failure. Invert a positive “OK” signal first. Match initial states and input constraints to the intended model.
- File creation alone does not establish a proof. Check `Property proved.` and the status, especially under a budget.
- Batch mode can skip a problem with an existing definite result. A combinational AIG gets a temporary register. Use [`sat`](sat.md) for a direct combinational query.

## Source and further reading

- [Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L119) · `abcVerify.c`
- [Abc_CommandPdr options and status](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L2951-L3194) · `abcVerify.c`
- [Abc_NtkDarPdr converts the AIG and checks traces](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcDar.c#L3336-L3374) · `abcDar.c`
- [Default parameters](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/pdr/pdrCore.c#L50-L85) · `pdrCore.c`
- [Pdr_ManSolve allocates budgets and exports invariants](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/pdr/pdrCore.c#L1864-L1908) · `pdrCore.c`
- [Pdr_ManSolveInt queries bad states](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/pdr/pdrCore.c#L1493-L1641) · `pdrCore.c`
- [Pdr_ManBlockCube handles proof obligations](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/pdr/pdrCore.c#L1347-L1478) · `pdrCore.c`
- [Pdr_ManGeneralize reduces state conditions](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/pdr/pdrCore.c#L1107-L1192) · `pdrCore.c`
- [Pdr_ManPushClauses propagates clauses](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/pdr/pdrCore.c#L207-L298) · `pdrCore.c`

- Aaron Bradley’s [SAT-Based Model Checking Without Unrolling](https://theory.stanford.edu/~arbrad/papers/IC3.pdf) develops IC3’s frames, inductive clauses and convergence test. Compare them with the interlock proof above.
