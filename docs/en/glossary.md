# Glossary

[简体中文](../zh/glossary.md)

Identify the representation before reading the numbers. The same design can be a graph of ANDs or a network of lookup tables. The paths counted by `lev` change with the representation.

## Circuits and workspaces

**BLIF · Berkeley Logic Interchange Format**　A text format for logic networks. In the [`read_blif`](commands/read_blif.md) example, find `.inputs` and `.outputs` to identify ports, then look at the local functions specified by `.names`.

**Current network / workspace**　`read` loads a circuit into the ordinary workspace. Commands such as `strash` and `balance` modify the current network. Reload the same input before comparing alternative flows. Use `&get` and `&put` to transfer results between the ordinary network and GIA.

**`i/o`, `lat`, `nd`, `and`, `lev`**　In [`print_stats`](commands/print_stats.md), start with primary input, output and register counts. The `nd` field counts logic nodes in the current representation, `and` counts AIG AND nodes and `lev` measures logic depth. The units may change after conversion.

**PI / PO · Primary input and output**　External ports of a design. Before comparing two files, verify that ports matched by name or by position have the same meaning. Registers introduce additional combinational boundaries.

**DAG · Directed acyclic graph**　Following edges never leads back to the starting node. Multiple consumers may share a result. Expanding a DAG into a tree can count that logic more than once.

**AIG · And-inverter graph**　Two-input AND nodes compute functions and edge markers encode inversion. For example, `a ∨ b = ¬(¬a ∧ ¬b)` costs one AND. The `and` field counts AND nodes. See [`strash`](commands/strash.md).

**GIA · Graph representation in ABC9**　Commands with `&` typically use a separate workspace. In these examples `&get` imports the network, `&ps` reports it and `&put` exports it back. Recheck port names and order after conversion. See [`&if`](commands/gia-if.md).

**Fanin / fanout**　Fanins supply signals to a node. Fanouts are its outgoing connections to consumers. If two outputs use `u`, replacing just one output leaves `u` in use.

## Local optimization

**Structural hashing**　Look up an AND by its two inputs including their polarities. An existing node can be reused for the same pair. Different associations may have different keys even when the functions agree.

**Cut / leaf / root**　A cut intersects every path from an input to the target node. Its boundary signals are the leaves and the target is the root. Treating leaves as local inputs isolates the function of the root.

**MFFC · Maximum fanout-free cone**　The largest cone whose internal signals have no consumers outside the cone. Removing its root may free this logic. Subtract the cost of the replacement when calculating savings. See [`rewrite`](commands/rewrite.md).

**NPN equivalence**　Functions related by input negation, input permutation and output negation share a class. Restore signal order and polarity when instantiating a library match.

**Zero-gain replacement**　As many nodes are added as removed. The connectivity can still change. The three `-z` flags in [`resyn2`](commands/resyn2.md) provide a way to study later effects.

## Choices and mapping

**Simulation signature / structural choice**　A signature records a node's responses to test patterns. Matching signatures suggest candidates. Once equivalence is proved, alternative structures can be kept for the mapper. See [`&dch`](commands/gia-dch.md).

**LUT · Lookup table**　A K-input LUT can store the `2ᴷ` output bits of any K-variable Boolean function. K is an upper bound on the number of inputs. One LUT can cover several ANDs.

**K-feasible cut / priority cut**　With at most K leaves the root function fits in one LUT. Priority cuts are a limited set retained after ranking by the current objective. `-K` limits width and `-C` controls how many cuts are kept.

**Area flow / exact area**　Area flow shares upstream cost among estimated consumers. Exact area uses changes in actual references for a local move in the current cover. Neither guarantees a globally smallest cover.

**Depth / delay**　`lev` counts levels. Count AND levels for an AIG and read LUT levels on the `Mapping` line after mapping. Physical delay also depends on cells, routing and timing constraints.

## Equivalence checking

**Miter**　XOR each pair of corresponding outputs, then OR the differences. A 1 means at least one output pair differs. See [`cec`](commands/cec.md).

**CNF · Conjunctive normal form**　An AND of clauses, each an OR of literals. A literal is a variable or its negation. A solver can search for an assignment satisfying both the circuit constraints and the mismatch condition.

**SAT / UNSAT / undecided**　For a mismatch query, SAT means a witness exists. UNSAT rules out a mismatch under the stated constraints. Reaching a limit without a decision leaves equivalence open.

**Counterexample / EXDC**　A counterexample is an input assignment causing an output mismatch. External don't-cares can mark conditions outside the comparison. Check whether the models and the checker use these conditions to understand the proof's scope.

**CEC / SEC**　Combinational equivalence checking aligns combinational inputs and compares outputs. Sequential equivalence checking also considers initial states and behavior across cycles. Revisit the property after moving registers.

## Sequential verification

**Frame / counterexample trace (CEX)**　Number frames from zero at the initial state. A sequential counterexample includes that state and a sequence of inputs. A bad output first asserted at frame 2 can only be detected once the search includes frames 0, 1 and 2. See [`bmc`](commands/bmc.md).

**BMC / PDR**　Bounded model checking looks for violations within a given number of frames. Property-directed reachability can prove a bad state unreachable for all time. Either method can run out of resources and leave the query undecided. See [`pdr`](commands/pdr.md).

**`Status`**　Run [`print_status`](commands/print_status.md) immediately after verification and interpret the result in context. For the safety examples on the learning path, `0` marks a counterexample, `1` a proof and `-1` an undecided result. The executable’s exit code has a different meaning.
