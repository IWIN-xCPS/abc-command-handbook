# `drw`

[简体中文](../../zh/commands/drw.md)

Rewrite local structures in a structurally hashed AIG with DAR, or select resubstitution with a nonzero `-K`.

![Cut truth table → Look up NPN alternatives → Score saved ANDs · If removing the old root frees three ANDs and the replacement reuses two of its three ANDs, only one new node is needed. The gain is two.](../figures/drw.svg)

## When to use

Run [`strash`](strash.md) first. Choose the default mode to tune the number of cuts retained per node or library implementations tried per class. To rebuild a signal using its neighbors, try `drw -K 6` and compare with the separate [`resub`](resub.md) command.

## Quick start

```abc
read examples/lab/adder8.blif
strash
print_stats
drw -l -v
print_stats
```

With level constraints enabled, read `Beg`, `End` and `Gain`. The 8-bit adder drops from 72 to 64 ANDs and stays at 18 levels.

```abc
read examples/lab/adder8.blif
strash
print_stats
drw -K 6 -l -v
print_stats
```

Reload the same adder. In the `DAR_RESUB` line, `commits=16` counts accepted replacements and `gain=16` counts total net savings. The result has 56 ANDs and 18 levels. These two counters can differ on other circuits.

## How it works

### How default rewriting scores a replacement

A cut is a set of signals intercepting every input path to a root. Treat these signals as local inputs and a truth table describes the root. DAR pads three-leaf cuts to four positions and looks up four-input functions up to input negation, permutation and output negation (NPN). `-C` controls how many boundaries survive. `-N` controls how many implementations the search examines within a function class.

Suppose removing the old root frees 3 ANDs. A candidate also uses 3 ANDs, but other parts of the graph already retain 2 of them. Building just 1 gives a net saving of `3 − 1 = 2`. This clears `-M 2` and fails `-M 3`. A shallower implementation wins ties. Constants and single literals that can be wired directly take an early path outside the library gain test.

### A nonzero K changes the algorithm

`drw -K 6` dispatches to DAR’s resubstitution implementation. It tries to express the target with signals already available. The cut may have 6 leaves while the rewrite library remains four-input. Changing algorithms also contributes to the difference between the two runs.

## Options

`drw [-C n] [-N n] [-M n] [-flzrvwh]   /   drw -K 4..10 [-lv]`. Each occurrence of a switch flips its setting.

| Option | Default | Effect |
|---|---|---|
| `-C` | 8 | Maximum cuts retained per root. |
| `-N` | 5 | Limit the prioritized subgraphs per function class. Internal class 1 retains all subgraphs. |
| `-M` | 1 | Minimum net AND saving for library candidates. Zero enables `-z`. |
| `-K` | 0 | Zero selects library rewriting. Values 4–10 select resubstitution and set its cut size. |
| `-f` | On | Maintain explicit fanout information. |
| `-l` | Off | Enable level constraints in either mode. |
| `-z` | Off | Allow zero-gain replacements. Enabling it forces `-M` to zero. |
| `-r` | On | Recycle cut storage when the heuristic triggers. |
| `-v` | Off | Print statistics for the active mode. |
| `-w` | Off | With `-v`, add statistics broken down by function class. |
| `-h` | — | Show usage. |

With nonzero `-K`, only `-l` and `-v` are compatible. Mentioning `-C`, `-N`, `-M`, `-f`, `-z`, `-r` or `-w` triggers usage even if a repeated switch restores its original setting.

## Pitfalls

- [`rewrite`](rewrite.md) enables level constraints by default. `drw` starts with them off, so copying `-l` between the two commands reverses its effect.
- The first and second `Tried` fields count work on nodes and cuts respectively. Use `Gain` and the two `print_stats` results to measure savings.

## Source and further reading

- [Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L116)
- [Abc_CommandDRewrite parses flags and enforces mode restrictions](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L1428-L1560)
- [Abc_NtkDRewrite converts between graph representations](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcDar.c#L1736-L1770)
- [Dar_ManDefaultRwrParams and backend selection in Dar_ManRewrite](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/dar/darCore.c#L51-L106)
- [Cut recycling, direct replacements and gain thresholds](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/dar/darCore.c#L129-L203)
- [Dar_LibPrepare selects candidates per class](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/dar/darLib.c#L492-L516)
- [Candidate scoring and depth comparisons](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/dar/darLib.c#L934-L983)
- [Conditions for detailed statistics](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/dar/darMan.c#L69-L123)
- [Separate Dar_ManResubRewrite entry point](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/dar/darResub.c#L2029-L2071)
- Algorithmic background in [DAG-Aware AIG Rewriting](https://people.eecs.berkeley.edu/~alanmi/publications/2006/dac06_rwr.pdf) · [Standardizing Boolean Transforms](https://people.eecs.berkeley.edu/~alanmi/publications/2024/tech24_resub.pdf).
