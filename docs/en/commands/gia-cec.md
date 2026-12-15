# `&cec`

[简体中文](../../zh/commands/gia-cec.md)

Check combinational equivalence in ABC9 by matching interfaces positionally.

![Match ports by position → Search for unequal outputs → Verdict or counterexample · For AND and OR, inputs (1, 0) give outputs 0 and 1. One mismatching assignment disproves equivalence.](../figures/gia-cec.svg)

## When to use

Use this for a GIA in the `&` workspace or for two AIGER or supported HDL files. If port order changed but names survived, consider [`cec`](cec.md), which matches names by default.

## Quick start

```abc
read examples/pilot.blif
strash
write_aiger -s before.aig
balance
&get
&cec before.aig
```

[`balance`](balance.md) updates the regular network. The command `&get` copies it to the GIA workspace. Comparing that copy with `before.aig` yields `Networks are equivalent.`.

```abc
read examples/flows/and.blif
strash
write_aiger and.aig
read examples/flows/or.blif
strash
write_aiger or.aig
&cec and.aig or.aig
```

Two filenames select direct file comparison. Look for output 0 in the `Disproved` line and the `NOT EQUIVALENT` verdict. At `a=1,b=0` the AND gate gives 0 and the OR gate gives 1.

## How it works

### Pair, simplify, solve

Input, output and register counts must agree. ABC expands native XORs and multiplexers in verification copies. `Gia_ManMiter` pairs corresponding outputs. By default `Cec_ManVerifyInt` checks simple cases such as all-zero inputs, uses SAT sweeping to merge proven equivalents, and can pass the unresolved remainder to a fallback checker.

The comparison follows interface positions. The first input on each side denotes the same bit even if names differ. If one side orders inputs `a,b` and the other `b,a`, the checker can compare `a ∧ ¬b` against `b ∧ ¬a`.

### Decode a small counterexample

The second example has only two inputs but may print `6'h22`. On this two-design path, verification copies with fewer than six combinational inputs are padded to six. Check the original input positions to identify the relevant bits. The printed word width can exceed the design’s input count.

## Options

`&cec [-C num] [-T num] [-M str] [-A kind] [-D str] [-B str] [-I str] [-F file] [-nmdbasxytvwh] [file1 [file2]]`. Each toggle reverses its setting.

| Argument | Default | Effect |
| --- | --- | --- |
| `file1 file2` | Auto | Zero files selects the current GIA and its spec path, one selects current GIA and file, and two selects two files. |
| `-C` | 1000 | SAT conflict budget per node. |
| `-T` | 0 | Approximate time budget in seconds. Zero is unlimited. |
| `-M` | Auto | Select the top HDL module. |
| `-A` | None | Abstract inferred `mem` or `mul` operators. Repeatable. |
| `-D` | None | Define an HDL macro. Repeatable. |
| `-B` | None | Cut at a named module. Repeatable. |
| `-I` | None | Cut at an exact rooted or top-relative instance path. Repeatable. |
| `-F` | None | Read one extra file with each HDL operand. Use `-M` for multiple tops. |
| `-n` | Off | Use naive SAT checking. |
| `-m` | Off | Check a miter already in the current GIA. Takes no filenames. |
| `-d` | Off | With `-m` treat an even output count as left/right pairs. |
| `-b` | Off | Compare with a saved GIA specification. |
| `-a` | Off | Write the two-design verification miter to `cec_miter.aig`. |
| `-s` | Off | Suppress routine reporting. |
| `-x` | Off | Select the Cec4 sweeping path. |
| `-y` | Off | Select the Cec5 sweeping path. |
| `-t` | Off | Use simulation. The two-design path allows at most 40 combinational inputs. Also accepts one `.truth` file for the current GIA. |
| `-v` | Off | Show progress. |
| `-w` | Off | Print solver statistics. |
| `-h` | — | Print usage. |

## Pitfalls

- `-n` selects a solving strategy. Matching always follows position. Transfer regular network changes with `&get`.
- Registers are combinational boundaries. After retiming use [`dsec`](dsec.md) to compare cycle behavior over reachable states.
- A cut proof assumes aligned abstract outputs. Verify removed internals separately.

## Source and further reading

- [Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L120) · `abcCec.c`
- [Options and HDL abstraction](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L2490-L2621) · `abcCec.c`
- [An existing miter in the current GIA](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L2638-L2737) · `abcCec.c`
- [Operands and interface checks](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L2755-L2899) · `abcCec.c`
- [Padding, miter construction and engine selection](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L2904-L3009) · `abcCec.c`
- [Default verification flow](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/cec/cecCec.c#L431-L575) · `cecCec.c`

- [Improvements to Combinational Equivalence Checking](https://people.eecs.berkeley.edu/~alanmi/publications/2006/iccad06_cec.pdf) discusses how simulation and SAT sweeping cooperate in combinational equivalence checking.
