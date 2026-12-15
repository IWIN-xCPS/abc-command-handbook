# `cec`

[简体中文](../../zh/commands/cec.md)

Check whether two circuits always produce the same outputs for the same combinational inputs. When ABC finds a difference, it usually reports an input that reproduces it, called a counterexample.

![AND and OR disagree at inputs 1 and 0](../figures/cec.svg)

## When to use

After an optimization such as [`resyn2`](resyn2.md), compare the current network with the original file. You can also compare two netlists directly. For designs with registers, `cec` treats state boundaries as combinational ports and checks one step of logic. Use sequential equivalence checking for behavior across clock cycles.

## Quick start

**Verify an optimization.**

```abc
read examples/pilot.blif
strash
balance
cec examples/pilot.blif
```

Expect `Networks are equivalent`. The original file supplies the reference and the current network contains the result of [`balance`](balance.md).

**Introduce a deliberate mismatch.**

```abc
read examples/pilot.blif
strash -i
cec examples/pilot.blif
```

[`strash -i`](strash.md) complements every primary output. This time `Networks are NOT EQUIVALENT` is the expected result. For example, with all 10 inputs low, `match` is 1 in the current network and 0 in the original file. An `undecided` result means the checker ran out of resources before reaching a conclusion.

### Controlled comparison

Each run compares two BLIF files in a fresh session. The first three vary the logic or proof engine. The last two change only the port correspondence.

| Command | Result | Witness or reason |
| --- | --- | --- |
| `cec and2.blif and2.blif` | Equivalent | Identical files |
| `cec and2.blif or2.blif` | Mismatch | a = 1, b = 0 |
| `cec -s and2.blif or2.blif` | Mismatch | a = 1, b = 0 |
| `cec left.blif swapped.blif` | Equivalent | Match names |
| `cec -n left.blif swapped.blif` | Mismatch | First bit 1, second bit 0 |

Both `left` and `swapped` implement `y = a ∧ ¬b`. The latter declares `b a` in place of `a b`. With positional input `1 0`, the left side sees `a=1, b=0` and the right side sees `b=1, a=0`. Check both input and output bindings before debugging internal logic.

[Glossary](../glossary.md) · [Method and inputs](../experiments.md)

## How it works

### A single counterexample disproves equivalence

Two circuits share one-bit inputs `a` and `b` and each drives an output `y`. The left circuit computes `L = a ∧ b` and the right one computes `R = a ∨ b`. XOR their outputs to build a mismatch detector called a miter. Its output `M = L ⊕ R` is 1 exactly when the two circuits disagree.

| a | b | Left L | Right R | Mismatch M |
| --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 | 1 |
| **1** | **0** | **0** | **1** | **1** |
| 1 | 1 | 1 | 1 | 0 |

Testing only `00` and `11` would show perfect agreement. Adding `a = 1, b = 0` exposes the difference. For multiple outputs, OR the pairwise XORs to obtain `M = (L₁ ⊕ R₁) ∨ … ∨ (Lₙ ⊕ Rₙ)`. A single mismatching pair makes `M` equal 1.

The question for a Boolean satisfiability (SAT) solver is **can any allowed input make `M = 1`?**

| Solver result | Conclusion | Next step |
| --- | --- | --- |
| SAT, satisfiable | An input makes the circuits disagree. | Replay the counterexample on both circuits and inspect the first differing output. |
| UNSAT, unsatisfiable | Equivalence holds for the chosen port correspondence and input constraints. | Confirm that the constraints capture the intended design. |
| `undecided` | The resource budget ran out without a verdict. | Try partitioning the outputs or adjust the budget for the active solver path. |

### Check structure first, then prove function

**Structural hashing** settles some cases immediately. ABC puts both circuits in a shared AND-inverter graph (AIG). After ordering inputs, `a ∧ b` and `b ∧ a` share the same node `u`. Their comparison `u ⊕ u` simplifies to 0. Complementary outputs produce `u ⊕ ¬u`, which simplifies to 1. The `strash -i` example above triggers this shortcut.

**Functional reduction** can recognize the same function in different structures. For example, `(a ∧ b) ∨ (a ∧ c)` and `a ∧ (b ∨ c)` have different top gates. Ordering the inputs alone cannot establish distributivity. If structural checks are inconclusive, the default path tests the all-zero input and tries a bounded SAT call. An unresolved problem may then enter the functionally reduced AIG (FRAIG) flow.

1. Simulate the internal nodes on many inputs. Group nodes with matching response patterns as candidates. The `00` and `11` rows above show how sampling can miss a difference.
2. For a candidate pair, ask SAT whether the nodes can disagree. Proving that they cannot lets the prover use one representative for both.
3. If a counterexample exists, simulate it again to split potentially many incorrect groups. Keep both nodes when a local check runs out of resources. The prover still has to decide the overall miter.

### Work through a SAT encoding

Conjunctive normal form (CNF) expresses a condition as clauses that must all hold. Each clause is an OR. Give the two outputs their own variables and encode the mismatch in the table above with eight clauses. This encoding is easy to check by hand. ABC can group logic before generating its own clauses.

| Condition | Clauses that must all hold |
| --- | --- |
| `L = a ∧ b` | `(¬L ∨ a) ∧ (¬L ∨ b) ∧ (L ∨ ¬a ∨ ¬b)` |
| `R = a ∨ b` | `(¬a ∨ R) ∧ (¬b ∨ R) ∧ (¬R ∨ a ∨ b)` |
| `M = 1` | `(L ∨ R) ∧ (¬L ∨ ¬R)` |

In the first row, the first two clauses require both inputs to be 1 whenever `L = 1`. The third clause enforces the converse. The last row requires at least one output high and forbids both being high. With `a = 1, b = 0`, the first row forces `L = 0` and the second forces `R = 1`. The last row holds. Omitting that row would only ask whether the two circuits can evaluate together, losing the mismatch condition.

### Which inputs and ports does the proof cover?

**Port correspondence defines the functions being compared.** ABC matches names by default. Suppose both circuits implement `y = a ∧ ¬b` but declare their inputs in the orders `a, b` and `b, a`. Positional matching with `-n` connects the first circuit’s `a` to the second circuit’s `b`. The vector `10` now yields 1 and 0. Check the wiring first if you see this kind of counterexample.

**External don’t-care conditions (EXDC) restrict the input domain.** The default, unpartitioned path applies a single-output mask `D` and checks `M ∧ ¬D`. Setting `D = a ⊕ b` in the example hides both mismatches. Only `00` and `11` must agree. An equivalence verdict now applies only to that restricted domain.

If only one network has EXDC, ABC uses its mask. If both have EXDC, ABC first compares the masks and then checks the main circuits under the first mask. Read both verdicts separately. The `-s`, positive `-P` and `-p` paths omit this masking step, so changing paths can change the question.

### When to choose a different checker

| Design situation | Choice |
| --- | --- |
| Logic optimization preserved the port names | Use `cec` to match ports by name. |
| The design is in ABC9’s GIA workspace and you have checked the port order | Consider `&cec`. This revision matches by position. `&cec -n` toggles naive SAT checking and `&cec -s` toggles silent operation. |
| Registers moved, the state encoding changed, or the proof must cover behavior from an initial state across cycles | Establish the initial conditions and cycle correspondence, then consider sequential equivalence tools such as `dsec`. |

`cec` treats register outputs as free inputs and compares the next-state signals as outputs. A counterexample may involve a state unreachable after reset. It still establishes a combinational difference. Sequential analysis determines whether that difference can occur in operation.

## Options

Use `cec [-T num] [-C num] [-I num] [-P num] [-psnvh] [file1 [file2]]`.

| File count | Networks compared |
| --- | --- |
| 0 | The current network and its recorded external specification file. That path must still be readable. |
| 1 | The current network and the named file. |
| 2 | The two named files. No initial network is required. |

Numeric arguments take nonnegative integers. Each occurrence of a toggle reverses its setting.

| Option | Default | Effect |
| --- | --- | --- |
| `-s` | Off | Select direct SAT solving. The default flow uses FRAIG + SAT. |
| `-n` | Off | Switch from name matching to positional matching of combinational inputs and outputs. |
| `-p` | Off | Automatically partition a multi-output problem. |
| `-P num` | 0 | Outputs per partition. Zero leaves the fixed size unspecified. |
| `-C num` | 10000 | Conflict limit for the direct SAT path. |
| `-I num` | 0 | Clause inspection limit for the direct SAT path. |
| `-T num` | 20 | Help describes an approximate limit in seconds. The default prover path in this revision does not apply that value. |
| `-v` | Off | Request verbose output. This revision’s default path leaves the Ivy verbosity setting unchanged. |
| `-h` | — | Print usage. |

If several solver options are present, priority runs from `-p` to positive `-P`, then `-s`, then the default flow. Only the direct SAT path uses `-C` and `-I`.

## Pitfalls

- **Check the port correspondence first.** By default, `write_aiger` omits port names. If you see `Primary input ... is different` followed by `Miter computation has failed`, the check could not start. Preserve names with `write_aiger -s` or use `cec -n` after confirming the port order.
- **Test the verdict in automated checks.** The command handler returns 0 after dispatching the solver regardless of the verdict. Look for the full phrase `Networks are equivalent` and handle mismatches, inconclusive runs and execution errors separately.
- The default path accounts for external don’t-care conditions (EXDC). The `-s` path constructs its miter differently. For designs with EXDC, first establish which input conditions the comparison should cover.

## Source and further reading

### Trace the quick start through the source

Follow `cec examples/pilot.blif`. In the second example the mismatch is already clear at step 4. Only unresolved cases need the prover.

1. **Select the networks.** [Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L107) points to [Abc_CommandCec](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L906-L1043). It parses options and calls [Abc_NtkPrepareTwoNtks](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abc/abcUtil.c#L1532-L1622) to duplicate the current network, read the reference file and convert the two networks to AIGs as needed.
2. **Select the checker.** With no partitioning or `-s`, the handler calls [Abc_NtkCecFraig](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcVerify.c#L123-L189). This function handles EXDC and invokes [Abc_NtkMiter](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcMiter.c#L59-L116) to build the mismatch detector.
3. **Connect the signals.** [Abc_NtkCompareSignals](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abc/abcCheck.c#L749-L762) checks the interfaces. `Abc_NtkMiterInt` builds both circuits in one graph. [Abc_NtkMiterFinalize](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcMiter.c#L281-L337) passes output pairs to [Abc_AigMiter](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abc/abcAig.c#L768-L807) for XOR and OR reduction. A second call on the EXDC path computes `M ∧ ¬D` instead.
4. **Check for a constant.** For a single-output miter, [Abc_NtkMiterIsConstant](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcMiter.c#L682-L713) returns 1 for constant 0 and 0 for constant 1. A return of −1 here means the structural check was inconclusive and solving should continue.
5. **Search for a difference.** The [default call site](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcVerify.c#L219-L224) enters [Abc_NtkIvyProve](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcIvy.c#L503-L594). It checks the all-zero input and then calls [Fra_FraigSat](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/fra/fraCec.c#L164-L275), where `Cnf_Derive` builds clauses and `sat_solver_solve` solves them. Unresolved problems can enter the iterations in [Ivy_FraigProve](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/ivy/ivyFraig.c#L308-L361), with a further SAT attempt available afterward.
6. **Interpret the result.** [Verdict handling](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcVerify.c#L219-L241) maps final results 1, 0 and −1 to equivalent, inequivalent and undecided. When a model exists, [Abc_NtkVerifyReportError](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcVerify.c#L906-L976) replays the same input on both networks. The trailing `Input pattern` lists only the inputs feeding the first failing output in the first network.

### Two branches worth exploring

- **Inside FRAIG.** [Ivy_FraigPerform_int](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/ivy/ivyFraig.c#L414-L433) calls [Ivy_FraigSimulate](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/ivy/ivyFraig.c#L1615-L1649) to group candidates, then [Ivy_FraigSweep](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/ivy/ivyFraig.c#L1968-L1995) to visit nodes. [Ivy_FraigAnd](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/ivy/ivyFraig.c#L2027-L2067) uses a local SAT result to merge, keep a node separate or resimulate a counterexample.
- **With `-s`.** [Abc_NtkCecSat](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcVerify.c#L56-L108) still checks for constants first. If needed, it restructures the miter and calls [Abc_NtkMiterSat](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcSat.c#L57-L116). In builds without CUDD the fallback implementation of [Abc_NtkMulti](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcMulti.c#L648-L652) returns a null pointer. Check your build settings if you see `Renoding for CNF has failed`.

For the other commands and port handling, see [`&cec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3024-L3049), [`dsec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L498-L516), [Port renaming](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abc/abcNames.c#L620-L627) and the [AIGER port name option](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2299-L2379).

### Reading guide

- Mishchenko, Chatterjee, Jiang and Brayton (2005), [FRAIGs: A Unifying Representation for Logic Synthesis and Verification](https://people.eecs.berkeley.edu/~alanmi/publications/2005/tech05_fraigs.pdf). Follow how simulation proposes candidate groups and SAT counterexamples refine them.
- Mishchenko, Chatterjee and Brayton (2006), [Improvements to Combinational Equivalence Checking](https://people.eecs.berkeley.edu/~alanmi/publications/2006/iccad06_cec.pdf). Section 2 covers miters and CNF encoding. Section 3.2 explains why the checker alternates SAT queries about internal nodes and circuit outputs.
