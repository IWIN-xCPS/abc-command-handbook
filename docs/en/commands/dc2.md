# `dc2`

[简体中文](../../zh/commands/dc2.md)

Run rewriting, refactoring and balancing on the current structurally hashed AIG and inspect the cumulative effect of several optimization passes.

![Rewrite, refactor, balance → Rewrite then RewriteZ → RefactorZ then RewriteZ · By default seven passes share one evolving graph. Z allows a change that saves no nodes but may expose a useful factor for a later pass.](../figures/dc2.svg)

## When to use

After [`strash`](strash.md), start with `dc2 -v` for a quick combinational optimization run. Use [`drw`](drw.md) to tune the rewrite search or [`drf`](drf.md) to set the refactoring cut size independently.

## Quick start

```abc
read examples/pilot.blif
strash
dc2 -v
print_stats
```

Follow the `lev` column. `Starting` shows 20 ANDs and 7 levels. The first `Balance` reaches 4 levels, the first `RewriteZ` returns to 5, and the final count remains 20 ANDs. The final statistics alone hide which pass changed the depth.

```abc
read examples/pilot.blif
strash
dc2 -b -v
print_stats
```

Restart from the original input and count three `Balance` rows. The second one leaves the depth at 5 and the last one brings it back to 4. Both runs end with 20 ANDs.

## How it works

### What each pass looks for

Rewriting searches a library for equivalent implementations of small functions. Refactoring derives factors from the truth table of a logic region. Balancing changes the grouping to shorten serial dependencies. The passes work on successive versions of the same graph, so a subexpression created in one pass may be available for reuse in the next.

| Order | Default stages | Purpose |
|---|---|---|
| 1–3 | `Rewrite → Refactor → Balance` | Seek node savings, then adjust depth. |
| 4–5 | `Rewrite → RewriteZ` | Search the balanced graph again, allowing zero gain on the second pass. |
| 6–7 | `RefactorZ → RewriteZ` | Allow zero gain in both searches. |

`-b` inserts one more balance after each of stages 5 and 7. The `Z` suffix allows replacements saving zero ANDs. For example, regroup `(a ∧ b) ∧ (c ∧ d)` as `((a ∧ b) ∧ c) ∧ d`. With private intermediates both use 3 ANDs, yet the depth rises from 2 to 3 for simultaneous inputs. This is why it helps to track both `and` and `lev`.

## Options

`dc2 [-blfpvh]`. Each occurrence of a switch flips its setting.

| Option | Default | Effect |
|---|---|---|
| `-b` | Off | Add two late balancing passes. One balancing pass runs even by default. |
| `-l` | Off | Enable level updates and constraints. The first rewrite still runs with them off. |
| `-f` | On | Maintain explicit fanout information during rewriting. |
| `-p` | Off | Filter rewrite candidates using estimated switching activity. |
| `-v` | Off | Report size and levels after each stage. |
| `-h` | — | Show usage. |

## Pitfalls

- [`compress2`](compress2.md) is a script alias in `abc.rc`. The `dc2` command calls DAR’s `Dar_ManCompress2` directly. Each has its own pass order, defaults and implementation.
- `-l` does not guarantee preservation of the initial depth across all passes. Check power after mapping even when using `-p`.
- Treat `Command has failed.` as a failure even when the command returns 0.

## Source and further reading

- [Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L118)
- [Abc_CommandDc2 checks the input, parses flags and replaces the network](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L1695-L1764)
- [Abc_NtkDC2 converts the AIG and calls DAR](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcDar.c#L1821-L1840)
- [Dar_ManCompress2 sets the pass order and parameters](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/dar/darScript.c#L235-L331)
- [Estimate switching activity before rewriting](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/dar/darCore.c#L92-L106)
- [Cost and switching tests for candidates](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/dar/darLib.c#L950-L971)
- Algorithmic background in [DAG-Aware AIG Rewriting](https://people.eecs.berkeley.edu/~alanmi/publications/2006/dac06_rwr.pdf).
