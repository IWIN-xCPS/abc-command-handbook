# `sat`

[简体中文](../../zh/commands/sat.md)

Decide whether any input can make the target of the current combinational network true.

![AND and OR differ on two inputs, yet AND always implies OR](../figures/sat.svg)

## When to use

First express your question as one signal. To find what activates a circuit, expose its enable signal as the output. To prove two implementations equal, build a difference output with [`miter`](miter.md). For input sequences over multiple cycles starting from reset, use [`bmc`](bmc.md) or [`pdr`](pdr.md).

## Quick start

```abc
read examples/flows/and.blif
strash
sat
write_cex sat.txt
print_status
```

The AND gate gives `SATISFIABLE` and `Status = 0`. The file `sat.txt` contains `11`, meaning `a=1,b=1` in input order. This combinational witness remains valid even though `print_status` also says `Cex is not defined.`.

```abc
miter -i examples/flows/and.blif examples/flows/or.blif
sat -C 1000
print_status
```

The second question asks whether AND can be true while OR is false. The result is `UNSATISFIABLE` and `Status = 1`. Thus `a ∧ b` implies `a ∨ b`. The flag `-C 1000` sets a conflict budget for this search.

### Controlled comparison

Let A be AND and B be OR. Start a fresh ABC session with `abc.rc` loaded for each row. Run the command in the second column followed by `sat; print_status`, using the default SAT budget.

| Target | Build the circuit | Result | `Status` |
| --- | --- | --- | --- |
| a ∧ b | `read_truth 8; strash` | SATISFIABLE | 0 |
| a ⊕ b | `read_truth 6; strash` | SATISFIABLE | 0 |
| 0 | `read_truth 0; strash` | UNSATISFIABLE | 1 |
| A ⊕ B | `miter examples/flows/and.blif examples/flows/or.blif` | SATISFIABLE | 0 |
| A ∧ ¬B | `miter -i examples/flows/and.blif examples/flows/or.blif` | UNSATISFIABLE | 1 |

Try `01`. A gives 0 and B gives 1, which disproves equivalence. Refuting the implication from A to B would require A to give 1 and B to give 0. None of the four inputs can do that, so the last row is unsatisfiable. The preceding XOR comparison catches differences in either direction.

`Status = 0` means an input makes the target high. To prove a behavior impossible, connect the violation to the target output and look for `UNSATISFIABLE`.

## How it works

### Derive the CNF of an AND gate

A formula in conjunctive normal form (CNF) requires all its clauses to hold. A clause is an OR of variables or their negations. Name a wire `y` and encode `y = a ∧ b` in both directions.

1. `¬y ∨ a` and `¬y ∨ b` require both inputs to be true whenever `y` is true.

2. `y ∨ ¬a ∨ ¬b` forces `y` to be true whenever both inputs are true.

3. Add the one-literal clause `y` to require a high output. Without it, `a=b=y=0` would satisfy the gate definition too.

Substitute `y=1`. The first two clauses reduce to `a` and `b`, forcing `11` without a guess. This is unit propagation. The second example also requires `¬(a ∨ b)`, hence `¬a` and `¬b`, giving an immediate contradiction.

### From circuit to search

On an AIG built by [`strash`](strash.md), `Abc_NtkMiterSat` creates clauses and simplifies them. Working back from the outputs, the encoder can combine AND chains into larger gates and handle multiplexers directly. The clause count can differ from three per AND. For a concrete file encoding, see [`write_cnf`](write_cnf.md).

If simplification leaves the answer open, `sat_solver_solve` starts the search. The solver assigns an undecided variable and propagates again. When every literal of a clause becomes false, a conflict occurs. The solver traces the assignments that caused it, learns a clause excluding that combination, and backtracks to a level where search can resume. This is conflict-driven clause learning (CDCL).

### Interpret the result in circuit terms

`SATISFIABLE` (0) gives a witness. For a single output, the command simulates it again to check it. If the output represents an error, the witness is a counterexample. `UNSATISFIABLE` (1) proves no input can activate the target. `UNDECIDED` (−1) leaves the question open. Increase the budget or try [`prove`](prove.md), which interleaves solving and logic simplification.

## Options

`sat [-C num] [-I num] [-vh]`. Each toggle reverses its setting.

| Argument | Default | Effect |
| --- | --- | --- |
| `-C` | 0 | Conflict budget. Zero leaves it unlimited. |
| `-I` | 0 | Clause inspection budget. Zero leaves it unlimited. |
| `-v` | Off | Show solver details. Encoding or simplification can settle the query before any search log appears. |
| `-h` | — | Print usage. |

## Pitfalls

- Choose the goal explicitly for multiple outputs. The AIG path adds one OR clause over all outputs. The BDD-based logic-network path asserts each output separately. For `x` and `¬x`, the former is always satisfiable and the latter impossible. Build one explicit target to avoid ambiguity.
- The network holds the combinational model in `pModel`. Use `write_cex` before replacing the network. Sequential traces have separate storage.
- Both limits count solver work and give no wall-clock guarantee. Networks with registers are rejected.

## Source and further reading

- [Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L79) · `abcSat.c`
- [Network checks, witness simulation and status](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L465-L577) · `abcSat.c`
- [Abc_NtkMiterSat encoding, simplification and solving](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcSat.c#L57-L130) · `abcSat.c`
- [AIG encoding and multiplexer recognition](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcSat.c#L497-L606) · `abcSat.c`
- [One top clause for an AIG](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcSat.c#L229-L239) · `abcSat.c`
- [Individual output constraints for logic networks](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcSat.c#L792-L918) · `abcSat.c`
- [Propagation, conflict analysis and backtracking](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bsat/satSolver.c#L1847-L1939) · `satSolver.c`
- [Writing the combinational model](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L3428-L3447) · `io.c`

- [An Extensible SAT-solver](https://link.springer.com/chapter/10.1007/978-3-540-24605-3_37) explains MiniSat’s propagation, decisions and clause learning. Read it alongside the search loop.
