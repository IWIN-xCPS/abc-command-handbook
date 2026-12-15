# `strash`

[简体中文](../../zh/commands/strash.md)

Convert the combinational logic of the current network into an AND-inverter graph (AIG). AND gates with the same inputs and edge polarities share one node.

![When can two outputs share an AND? ABC orders the two inputs before lookup. A dot joins wires. The open circle inverts b, so that pair has a different key.](../figures/strash.svg)

## When to use

After loading BLIF with [`read`](read.md), run `strash` to prepare for [`rewrite`](rewrite.md), [`refactor`](refactor.md) or [`resub`](resub.md). It replaces the current network in the regular workspace. The standard `abc.rc` defines the shorthand `st`.

## Quick start

**Inspect the change in representation.**

```abc
read examples/pilot.blif
print_stats
strash
print_stats
```

Check that `i/o` and `lat` stay the same. The sample starts with 14 logic nodes (`nd = 14`) and ends with 20 two-input AND gates (`and = 20`). One logic node may require several gates, so the difference between these counts does not measure area change.

**Check that the conversion preserves function.**

```abc
read examples/pilot.blif
strash
cec examples/pilot.blif
```

[`cec`](cec.md) checks the current AIG against a fresh copy of the design read from disk. Expect `Networks are equivalent`.

## How it works

An AIG uses two-input AND gates and marks inversions on edges. ABC traces back from the outputs and builds nodes in dependency order. For each input pair it tries local simplifications, orders the edges by node ID and looks up the pair with its polarities in a hash table. A match lets ABC reuse an existing node.

For example, outputs requiring `a ∧ b` and `b ∧ a` can share one AND gate. In `a ∧ ¬b` one edge has a different polarity, so that gate cannot be reused for this pair. Recognizing more complex Boolean equivalences may require further reasoning.

### Count a small AIG with sharing

Suppose three outputs are `p = a ∧ b`, `q = b ∧ a` and `r = ¬p ∨ c`. De Morgan’s law gives `r = ¬(p ∧ ¬c)`.

| Signal | Lookup or creation | Running AND count |
|---|---|---|
| `p` | Create `n₁ = a ∧ b`. | 1 |
| `q` | The ordered inputs match `n₁` exactly, so reuse it. | 1 |
| `r` | Create `n₂ = n₁ ∧ ¬c` and complement its output edge. | 2 |

All three output ports remain. Outputs `p` and `q` share one signal. Neither inversion in the implementation of `r` requires a new AND. Similarly, `x ∧ x` can wire through to `x` and `x ∧ ¬x` can go straight to constant 0. These local simplifications happen before the hash lookup.

### Where structural sharing stops

`(a ∧ b) ∧ c` and `a ∧ (b ∧ c)` have the same truth table. Their roots see different pairs, `(ab, c)` and `(a, bc)`. Even if they land in the same hash bucket, the lookup still compares the actual fanins with their polarities. Try [`balance`](balance.md) to change grouping or [`ifraig`](ifraig.md) to prove equivalence between different structures.

This command connects the local functions into **one AIG shared across the network**. Some logic networks also show `aig` in their statistics because the individual node functions use local AIGs. For a step requiring a structurally hashed network, run `strash` explicitly and check the `and` field in `print_stats`.

## Options

Use `strash [-acrih]`. Specifying a toggle once reverses its initial state.

| Option | Default | Effect |
| --- | --- | --- |
| `-a` | Off | When converting a logic network, also visit nodes outside the fan-in cones of the combinational outputs. |
| `-c` | On | Toggle cleanup of dangling nodes after conversion. Specifying it once disables cleanup. |
| `-r` | Off | The parser accepts this flag. The code for reusing recorded subgraphs is commented out in this revision. |
| `-i` | Off | Complement every primary output (PO). This changes the output functions. |
| `-h` | — | Print usage. |

## Pitfalls

- **Keeping dangling logic takes more than `-a`.** For a logic network, `-a` expands the traversal and `-c` turns off final cleanup. The `all` and `DFS` labels for `-c` in the help text describe a Boolean switch misleadingly.
- **Running this on an existing AIG rebuilds it.** This path ignores `-a` and `-r` and drops structural choices created by commands such as [`dch`](dch.md). To use those choices for mapping, proceed directly to [`if`](if.md).
- Leave out `-i` to preserve function. The [`cec` counterexample](cec.md) shows what happens when you enable it.

## Source and further reading

- [Abc_NtkStrashPerform traverses logic nodes and builds the new graph](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcStrash.c#L413-L443)
- [Abc_AigAndCreate creates and inserts a new node](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abc/abcAig.c#L319-L348)
- [Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L111) · [Options and output inversion](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L190-L257)
- [Logic network conversion](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcStrash.c#L265-L304) · [Existing AIGs](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcStrash.c#L49-L80) · [Recorded subgraphs](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcStrash.c#L482-L505)
- [Simplification, input ordering and hash lookup](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abc/abcAig.c#L403-L460)
