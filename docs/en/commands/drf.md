# `drf`

[简体中文](../../zh/commands/drf.md)

Factor local truth tables in the current AIG and compare the actual node costs of the old and new implementations.

![A removable cone for ab + ac → Try a(b + c) → One fewer AND if isolated · Compare removable nodes with the cost of new ones. An old product still used by another output must stay. DAR also considers the complemented function.](../figures/drf.svg)

## When to use

Use [`strash`](strash.md) to build a structurally hashed AIG. If small library cuts in [`drw`](drw.md) have stopped saving nodes, try the larger cuts available to `drf`. Start with defaults, then test the effects of relaxing the gain requirement and extending the boundary separately.

## Quick start

```abc
read examples/pilot.blif
strash
print_stats
drf -z -v
print_stats
```

Start this comparison with zero gain allowed. `Used = 8` and `Gain = 0` show that replacements took place while the AND count stayed at 20. Depth fell from 7 to 4.

```abc
read examples/pilot.blif
strash
print_stats
drf -z -e -v
print_stats
```

Keep `-z` and add only `-e`. Now `Extended = 11`, `Used = 8` and `Gain = 1`. Eleven cut extensions lead to a final saving of one AND at the same depth of 4.

## How it works

### Find nodes that may become removable

Removing a root can leave upstream nodes with no users. Together with the root, these nodes form its maximum fanout-free cone (MFFC). DAR bounds collection by a level floor of `max(0, root level − 10)`. It skips regions smaller than `-M`. When the boundary has more than `-K` signals, it looks for a cut favoring reconvergent paths. When the boundary is small, `-e` may add a second cut extending toward the inputs.

### Determine which factorization saves gates

Treat the cut leaves as variables. Compute an irredundant sum of products (ISOP) for the root function and its complement, factor both and restore the original polarity. AIGs express OR with complemented edges, so `(a ∧ b) ∨ (a ∧ c)` takes 3 ANDs. Factoring out `a` gives `a ∧ (b ∨ c)` with only 2.

This saving assumes both old products are removable. If each also drives another output, only the original OR can disappear. Building 2 new nodes would then cost one extra AND, which even `-z` rejects.

## Options

`drf [-M n] [-K n] [-C n] [-elzvwh]`. Each occurrence of a switch flips its setting.

| Option | Default | Effect |
|---|---|---|
| `-M` | 2 | Minimum MFFC node count worth trying. |
| `-K` | 12 | Maximum cut leaves, from 4 to 15. |
| `-C` | 5 | Reserved cut slots. Keep the default or use at least 2. |
| `-e` | Off | Try an additional cut extending beyond the MFFC when eligible. |
| `-l` | Off | Enable level constraints. |
| `-z` | Off | Allow replacements saving zero ANDs. |
| `-v` | Off | Report attempts, extensions, accepted cuts and savings. |
| `-w` | Off | Set the extra verbosity flag. The main pass in this revision adds no output for it. |
| `-h` | — | Show usage. |

Help describes `-C` as a limit on cuts tried. The main loop accesses slots 0 and 1 unconditionally in this revision, so avoid 0 and 1. Increasing the allocation does not automatically enumerate more cuts.

## Pitfalls

- [`refactor`](refactor.md) uses `-M` for net savings. Here `-M` screens the size of the region under consideration. The commands also start with opposite `-l` defaults.
- A K-leaf truth table has `2ᴷ` assignments. Raising the limit from 12 to 15 raises the maximum from 4,096 to 32,768. Inspect `Extended` and `Gain` before expanding the search.

## Source and further reading

- [Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L117)
- [Abc_CommandDRefactor checks ranges and input](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L1574-L1681)
- [Abc_NtkDRefactor converts and returns the network](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcDar.c#L1784-L1807)
- [Defaults and storage for cuts and truth tables](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/dar/darRefact.c#L85-L125)
- [Dar_ManRefactor screens MFFCs, extends cuts and commits replacements](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/dar/darRefact.c#L496-L595)
- [Dar_ManRefactorTryCuts factors both polarities](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/dar/darRefact.c#L359-L461)
- [Dar_RefactTryGraph estimates added nodes and levels](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/dar/darRefact.c#L228-L290)
