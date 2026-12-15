# `miter`

[简体中文](../../zh/commands/miter.md)

Build a circuit whose output flags a difference between two designs, ready for a solver to find a distinguishing input.

![Shared inputs a=1, b=0 → AND = 0, OR = 1 → XOR = 1, mismatch · For implication mode (-i), a violation needs AND = 1 and OR = 0. No input pair can produce that result.](../figures/miter.svg)

## When to use

Use this to isolate differing outputs, test a one-way implication, or send a comparison to [`sat`](sat.md) or [`write_cnf`](write_cnf.md). For a direct combinational comparison, use [`cec`](cec.md).

## Quick start

```abc
miter examples/flows/and.blif examples/flows/or.blif
print_stats
sat
```

Both designs share inputs `a,b`, giving `i/o = 2/1`. The result is `SATISFIABLE`. Try `10`. AND gives 0, OR gives 1, and the difference output is 1.

```abc
miter -i examples/flows/and.blif examples/flows/or.blif
sat
```

The result is now `UNSATISFIABLE`. Whenever AND is true, OR must be true. Swap the files and `10` refutes the reverse implication.

## How it works

### Build a bad output

After aligning inputs, ABC copies both designs into one AND-inverter graph (AIG). Identical structures can share nodes. Each output pair gives `dᵢ = Lᵢ ⊕ Rᵢ`. The combined signal `bad = d₀ ∨ d₁ ∨ …` flags any mismatch. In a combinational design, proving that `bad` cannot be true proves equality of all outputs.

With `-i` the violation is `Lᵢ ∧ ¬Rᵢ`, the one case in which the implication fails. The second example reduces to `a ∧ b ∧ ¬(a ∨ b)`. It requires `a` to be both 1 and 0.

### Register boundaries change the question

By default each design keeps its registers. Pass the resulting sequential miter to [`pdr`](pdr.md) to ask whether any difference is reachable from reset. With `-c`, matching present-state bits become shared inputs and next-state bits join the comparison. This admits arbitrary states, including unreachable ones.

## Options

`miter [-P num] [-cimtnh] [file1 [file2]]`. Each toggle reverses its setting.

| Argument | Default | Effect |
| --- | --- | --- |
| `file1 file2` | Auto | Use current network and specification with no files, current network and file with one, or left and right files with two. |
| `-P` | 0 | Output pairs per group. Zero disables partitioning. Use a positive size with `-c` and avoid combining it with `-m`. |
| `-c` | Off | Cut at registers to build a combinational miter. |
| `-i` | Off | Detect a true left output paired with a false right output. |
| `-m` | Off | Emit one XOR per pair. This takes precedence over `-i`. |
| `-t` | Off | XOR adjacent output pairs in the current AIG, bypassing file loading. |
| `-n` | Off | Ignore names and match by position. |
| `-h` | — | Print usage. |

## Pitfalls

- The miter replaces the current network. Save the original first if you need it.
- Name matching may reorder inputs alphabetically. Check input order before interpreting a witness. Use `-n` only after verifying positions on both sides.
- Use `-t` on an existing AIG with an even output count. Partitioning expects one pair per combinational output. Incompatible options can trigger an assertion.

## Source and further reading

- [Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L103) · `abcCec.c`
- [Entry point and option precedence](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L307-L440) · `abcCec.c`
- [Selecting two operands](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abc/abcUtil.c#L1532-L1622) · `abcUtil.c`
- [Interface alignment and AIG construction](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcMiter.c#L59-L115) · `abcMiter.c`
- [Partitioning and separate outputs](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcMiter.c#L281-L362) · `abcMiter.c`
- [XOR and implication](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abc/abcAig.c#L768-L807) · `abcAig.c`
- [Pairing an existing network’s outputs](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abc/abcNtk.c#L751-L786) · `abcNtk.c`
