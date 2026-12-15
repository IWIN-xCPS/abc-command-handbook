# `pdr2`

[简体中文](../../zh/commands/pdr2.md)

Check sequential safety with an alternative property-directed reachability engine. Start with a time limit before tuning induction and generalization.

![Bad state q = r = 1 → No transition reaches it → Candidate invariant ¬q ∨ ¬r · For safe.blif the clause holds at reset and after every transition. PDR searches for such blocking clauses. The drawing gives a hand proof.](../figures/pdr2.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/flows/safe.blif
strash
pdr2 -T 3
```

Example output

```text
Property proved.  Time =     0.01 sec
```

## How it works

The `-T 3` setting gives a three-second budget. Use `-B` to choose a schedule. Its default 4 selects the tuned structural schedule.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
pdr2 [-FTSXYANZQDERCPMGKUJHB <num>] [-LI <file>] [-O <num|NAME=value>] [-cgopluktedrbxjsOWVmfqianvywzh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F num` | Help entry · limit on timeframes explored to stop computation | 0 |
| `-T num` | Help entry · runtime limit, in seconds (0 = no limit) | 0 |
| `-S num` | Help entry · random seed | 0 |
| `-X num` | Help entry · max number of CTGs handled per literal drop | 3 |
| `-Y num` | Help entry · effort limit on blocking CTGs | 1 |
| `-A num` | Help entry · start the abstraction after this many seconds | 0 |
| `-N num` | Help entry · max number of lifting iterations (0 = until no change, -1 = no SAT lifting) | 0 |
| `-Z num` | Help entry · cap on the CTG blocking effort in dynamic mode | 1 |
| `-Q num` | Help entry · obligation activity threshold for CTG in dynamic mode | 10 |
| `-D num` | Help entry · first dynamic slice in -C units (doubles, 0=dynamic only, -O DYNRUN=1 for plain runs) | 4 |
| `-C num` | Help entry · first budget of the CTG phases, in nominal seconds (12 M solver propagations each) | 16 |
| `-E num` | Help entry · end dynamic phase if obligations at a level exceed num and 3x the prior peak (0=off) | 10000 |
| `-R num` | Help entry · obligation queue restart budget per level in millions of propagations (doubles, 0=off) | 0 |
| `-P num` | Help entry · time limit (sec) of the scorr preprocessing (with -q) | 10 |
| `-M num` | Help entry · first abstraction budget with -t, -B, or -V (12M propagations per unit) | 8 |
| `-G num` | Help entry · refine (0=recorded pseudo-inputs, 1=all outside flops, 2=treb, 3=treb + intermediate frames) | 0 |
| `-K num` | Help entry · order per frame (0=deepest chain, 1=shortest cube, 2=last queued, 3=shortest then last queued) | 1 |
| `-U num` | Help entry · justify and weaken predecessors by ternary simulation (0=off, 1=before SAT core, 2=instead) | 0 |
| `-J num` | Help entry · order of the removal trials: 0 = highest activity first, 1 = lowest first, 2 = by flop index | 0 |
| `-H num` | Help entry · generalize (0=rIC3 MIC with down/CTG, 1=treb two-orbit literal removal with core shrinking) | 0 |
| `-L file` | Help entry · the log file name | no logging |
| `-I file` | Help entry · the invariant file name; the design is written as &lt;name>_design.aig | inv.pla |
| `-c` | Help entry · toggle generalization with counterexamples to generalization | yes |
| `-g` | Help entry · toggle choosing CTG effort from obligation activity (no dropping) | yes |
| `-o` | Help entry · toggle dropping proof obligations that keep failing | yes |
| `-p` | Help entry · toggle ordering literals by the parent lemma | yes |
| `-l` | Help entry · toggle cheap model-based lifting before the SAT-core lift | yes |
| `-u` | Help entry · toggle asserting the property in completed frames | yes |
| `-k` | Help entry · toggle caching counterexamples to propagation | yes |
| `-t` | Help entry · toggle localization abstraction of flops | no |
| `-e` | Help entry · toggle removing unused flops from the abstraction | yes |
| `-r` | Help entry · toggle refining with all pseudo-inputs of a spurious CEX | no |
| `-b` | Help entry · toggle gating flop outputs with a reset flop (with -t) | yes |
| `-x` | Help entry · toggle refining by ternary-simulation minimization | yes |
| `-j` | Help entry · toggle minimum CTG effort for top-level obligations | no |
| `-s` | Help entry · toggle the semantic containment check of obligations | no |
| `-f` | Help entry · toggle starting with a dynamic phase instead of a CTG phase (with -t or -O DYNRUN=1) | no |
| `-q` | Help entry · toggle simplifying the design with signal correspondence (scorr) first | no |
| `-i` | Help entry · toggle assuming the negation of the cube in the blocking query | no; yes with -t |
| `-a` | Help entry · toggle treb's obligation order (shortest cube first) instead of deepest chain first | yes |
| `-n` | Help entry · toggle passing invariant lemmas between runs 0 and 1 (with -t or -O DYNRUN=1) | no |
| `-m` | Help entry · toggle generalizing the lemmas that block CTGs | yes |
| `-O [num or NAME=value]` | Help entry · Alone, toggle keeping obligations pushed past the last frame. A number sets the JFTR conflict budget. Repeat NAME=value to override settings | yes |
| `-B num` | Help entry · Schedule. 0 to 2 select direct with that many abstraction runs, 3 original structural, 4 tuned structural, 5 tuned direct, 6 checked PDR policy | 4 |
| `-W` | Help entry · toggle moving new lemmas to frame infinity when inductive relative to it | no |
| `-V` | Help entry · toggle running CTG generalization with the weakening by simulation as another alternating run | no |
| `-y` | Help entry · toggle verifying the inductive invariant | yes |
| `-d` | Help entry · toggle dumping the inductive invariant (with the solved design, see -I) | no |
| `-v` | Help entry · toggle printing verbose information | no |
| `-w` | Help entry · toggle printing very verbose information | no |
| `-z` | Help entry · toggle silent solver execution | no |
| `-h` | Help entry · print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L120) · [`Abc_CommandPdr2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L2880)

Symbols in the handler · [`Abc_CommandPdr2Run`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L2900) · [`Abc_Pdr2ReadSwitch`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L2905) · [`Gip_OptionsPush`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L2929) · [`Gip_OptionsPop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L2931)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
