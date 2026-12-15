# `compress2`

[简体中文](../../zh/commands/compress2.md)

Follow the ten passes of `resyn2` with `-l` on every pass, relaxing level constraints to allow more opportunities for AND reduction.

![b → rw → rf → b → rw → rwz → b → rfz → rwz → b · Each of these ten passes takes -l to relax level constraints. Compare AND count and depth together to see the tradeoff.](../figures/compress2.svg)

## When to use

Compare `compress2` with [`resyn2`](resyn2.md) when AIG size matters and extra depth is acceptable. Start with the latter for a tight depth budget. Both scripts require `abc.rc`.

## Quick start

Start ABC in the handbook root and enter `source abc.rc` to load the example scripts.

```abc
read examples/pilot.blif
strash
print_stats
compress2
print_stats
```

The example goes from 20 ANDs and 7 levels to 19 ANDs and 5 levels. Even with relaxed level requirements, the result can be shallower than the input.

```abc
read examples/pilot.blif
strash
resyn2
print_stats
read examples/pilot.blif
strash
compress2
print_stats
```

Reload the input between optimizations. `resyn2` gives 19 ANDs at 4 levels and `compress2` gives 19 at 5. On these two AIG metrics, `resyn2` is preferable for this example.

## How it works

### Which decisions change across the ten steps

The sequence starts with `b -l → rw -l → rf -l → b -l`. It continues with `rw -l → rwz -l → b -l → rfz -l → rwz -l → b -l`. The extra `-l` in every step distinguishes it from the corresponding pass in `resyn2`.

| Passes | Effect of `-l` |
|---|---|
| [`balance`](balance.md), steps 1, 4, 7, 10 | Broaden the pairing range so a later signal can be chosen to reuse an existing AND. |
| [`rewrite`](rewrite.md), steps 2, 5, 6, 9 | Relax the required level when evaluating library candidates. Steps 6 and 9 also allow zero gain through `rwz`. |
| [`refactor`](refactor.md), steps 3 and 8 | Lift the original required level for new factorizations. Step 8 also allows zero gain through `rfz`. |

Suppose a root must arrive by level 4. A replacement that reuses existing logic saves one AND but arrives at level 5. A required-level check would rule it out. Relaxing the check allows it to compete. The second run also illustrates why having more local options need not produce a smaller final graph.

## Options

This script alias takes no options of its own. Check the local definition with `alias compress2`. To change a particular pass, expand that step instead of appending a switch to the alias.

## Pitfalls

- `-l` toggles a setting. Each underlying command here starts with level priority enabled, while [`drw`](drw.md) and [`drf`](drf.md) start with level constraints disabled.
- [`dc2`](dc2.md) calls an internal routine named `Dar_ManCompress2` with a different pass sequence and parameters. Check area and timing on the target implementation even after an AIG size reduction.

## Source and further reading

- [Compare resyn2 and compress2 step by step](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L110-L115)
- [Definition of b](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L28)
- [Definitions of rw, rwz, rf and rfz](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L81-L84)
- [Eligible pairs for sharing during balancing](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcBalance.c#L268-L281)
- [Required level during rewriting](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/rwr/rwrEva.c#L75-L81)
- [Levels and zero gain during refactoring](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcRefactor.c#L162-L172)
- [Alias lookup and definition](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L541-L572)
- [Expansion and argument forwarding for multi-step aliases](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmdUtils.c#L270-L375)
- Algorithmic background in [DAG-Aware AIG Rewriting](https://people.eecs.berkeley.edu/~alanmi/publications/2006/dac06_rwr.pdf).
