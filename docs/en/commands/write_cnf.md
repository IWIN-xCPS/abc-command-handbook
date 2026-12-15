# `write_cnf`

[简体中文](../../zh/commands/write_cnf.md)

Export a satisfiability query for the current circuit as DIMACS CNF for an external SAT solver.

![Two-input AND → Encode SAT query → gate.cnf · The header p cnf 5 5 gives the highest variable index and the clause count. The five clauses contain nine literals in total.](../figures/write_cnf.svg)

## When to use

Use this on a combinational [`miter`](miter.md) to save a standalone problem, inspect clauses or compare solvers. To solve within ABC, use [`sat`](sat.md). The standard alias is `wc`.

## Quick start

```abc
read examples/flows/and.blif
strash
write_cnf -v gate.cnf
sat
```

The first non-comment line of `gate.cnf` is `p cnf 5 5`. Variable indices go up to 5 and there are five clauses. The log also reports nine literals. The subsequent `sat` returns `SATISFIABLE` on the current network.

```abc
miter -i examples/flows/and.blif examples/flows/or.blif
write_cnf -f -v implication.cnf
sat
```

The fast encoding has five variables, seven clauses and 15 literals. The `sat` result is `UNSATISFIABLE`. No input makes AND true and OR false.

## How it works

### Decode the five actual clauses

In DIMACS a positive integer denotes a variable, a negative one its negation, and zero ends a clause. Label variables 2, 3 and 4 of `gate.cnf` as `y,a,b`. The first three clauses encode an AND gate.

1. `2 -3 -4 0` means `y ∨ ¬a ∨ ¬b`. Both inputs true force a true output.

2. `-2 3 0` and `-2 4 0` mean `¬y ∨ a` and `¬y ∨ b`. A true output forces both inputs true.

3. `-5 0` fixes variable 5 to false and `2 0` asserts the target. Variables 2, 3 and 4 must all be true. Variable 1 does not occur in the clauses and is free.

The default path calls `Cnf_Derive` and the fast path calls `Cnf_DeriveFast`. ABC can adjust polarities before export. Encoding may introduce auxiliaries or renumber variables, so the first model bits need not correspond to primary inputs.

## Options

`write_cnf [-nfpcvh] <file>`. Each toggle reverses its setting.

| Argument | Default | Effect |
| --- | --- | --- |
| `<file>` | Required | Destination DIMACS path. |
| `-n` | On | Use the newer AIG encoder by default. Specify once for the legacy path. |
| `-f` | Off | Use the fast AIG encoder, taking precedence over `-n`. |
| `-p` | Off | Use all prime implicants for legacy logic-network encoding. Disabled on AIG input. |
| `-c` | On | Adjust variable polarity in the newer and fast paths. |
| `-v` | Off | Show AIG statistics in addition to CNF counts. |
| `-h` | — | Print usage. |

## Pitfalls

- The default and fast paths require an AIG. Prefer a single combinational output. The default export asserts each output separately, while the AIG path of `sat` requires at least one true output.
- The following `sat` does not reload the file. To validate the export independently, solve the DIMACS clauses directly. The legacy path can omit the file for empty logic or a trivially unsatisfiable query.

## Source and further reading

- [Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L161) · `io.c`
- [Entry point and option precedence](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2825-L2909) · `io.c`
- [CNF derivation and polarity adjustment](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcDar.c#L2038-L2087) · `abcDar.c`
- [Output unit clauses](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/cnf/cnfWrite.c#L372-L390) · `cnfWrite.c`
- [Legacy path restrictions](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioWriteCnf.c#L48-L86) · `ioWriteCnf.c`
