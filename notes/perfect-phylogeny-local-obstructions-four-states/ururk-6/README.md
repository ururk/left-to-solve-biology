# Reducing the one-four-block question to eight through ten columns

Proposed mathematical result, conditional on [candidate #3727](https://github.com/ururk/left-to-solve-biology/tree/12fec61e07855f6c4408187c45d310240825394e/notes/perfect-phylogeny-local-obstructions-four-states/ururk-5) including its low-column conclusions. This is a reduction for a subclass of the five-state problem. The numerical lower-bound contract asks for a different form of evidence.

A block is a nonsingleton state and a gap is a singleton state. Ordinary characters have two blocks. Low means at most four states including the gaps. In complete tables with all but at most one character ordinary and the remaining character having at most four blocks, I propose the following.

1. Every column-minimal incompatible family of size seven uses five states in every column.
2. If seven-locality fails in this class, there is a column-minimal failure of size eight, nine or ten.

Columns with fewer than two blocks can be discarded. The size restriction concerns a smallest counterexample. A bound on the largest minimal obstruction does not follow from it alone.

## The low seven-column test

Assume a column-minimal incompatible family of seven with a low column. Minimize rows and then total observed arity within this class. Every single row deletion works, since deleting rows preserves all the column-deletion displays and cannot increase any arity or block count. By #3727 we need a four-block character T. By its nine-taxon premise at least ten rows are needed. By the singleton lemma (#2400) every row has a gap. There are at most 18 gaps, since six ordinary columns have at most three each, T at most one, and some column is low. Thus 10 ≤ N ≤ 18 and there are at least two uniquely gapped rows, at least one outside the gaps of T. Choose such a row x with unique ordinary gap in J.

Use also the two minimality conditions from #3727. Each ordered pair of distinct rows y,z has some block containing y and missing z, or one could restore y beside z. At any gap and for any proposed target block, another column has a block containing that row and missing the target. Otherwise one can merge the gap into the target in each proper display by subtree Helly, contradicting arity minimality. The changed full table remains incompatible since the singleton can be restored at its leaf. At x at least two of its nonsingleton classes intersect only in x. Otherwise their hulls in a display without x have a common point, permitting restoration.

## Orientations

Root at x. For a split call the nonroot side its away side, and the other side its prior side. Require the clade of the away side to miss the prior side. The only free ordinary orientation belongs to J. Write A for the block of T containing x. The weak test requires its three other blocks to avoid A in their rooted clades. The full test chooses a total order of those three blocks and requires each to avoid all earlier blocks, including A. Use the rooted criterion of [#3662](https://github.com/ururk/left-to-solve-biology/tree/4a105a3b1cc82adcc7913bdada194e6cf1a9a898/notes/perfect-phylogeny-local-obstructions-four-states/ururk-3). A conflict consists of away blocks connected by intersection, with the union meeting the prior side of each participating ordinary character and an earlier block of T than all participating T blocks if present. For the weak test this earlier block must be A.

A minimal conflict has at most five vertices, counting individual away blocks. For a fixed order, give all its participating T vertices the same forbidden set consisting of the blocks earlier than its earliest participating T vertex. A smaller conflict with this weakening would also fail under the original order. Every connected growth of the conflict strictly enlarges the union at each step. Otherwise a redundant vertex could be removed, preserving connectivity and all contacts. Remove a noncut vertex, retaining a vertex meeting the forbidden set of T if T participates. This is possible by the two leaves of a spanning tree. The remaining connected set needs a vertex whose forbidden set now misses its union by minimality. This vertex is ordinary because a contact for T remains. Grow from it. All new taxa in this growth must be gaps of that ordinary column. Thus a conflict of size m requires m−2 ≤ 3. The same proof applies with A as the only forbidden set of T.

Each orientation of J fails, and any weak failure must involve J. When an orientation passes the weak test, all six orders have deep conflicts whose unions miss A. Such a conflict uses one or two of the three later T blocks and meets a different one earlier than all of them. All its contacts survive after dropping A except x. If both orientations pass weakly this contradicts row minimality.

Allocate the five deletions outside T and J to displaying orientations. If both fail weakly, call orientation 0 one that works without T. Its conflicts must use J and T. At most three deletions can be allocated to it, since every allocated column belongs to any such weak conflict. At most four can use orientation 1. This is group two in the checker.

## One weak failure

Name P the away side of J in the weakly failing orientation 0, and Q its away side in orientation 1. A display after deleting J supplies an order of T. A deep conflict for that order in orientation 1 must involve J, so Q misses A. Deleting any y in A except x must permit orientation 0, since all six deep failures survive. Fix a weak conflict for orientation 0. It needs at most nine witness taxa by retaining four spanning contacts and five outgoing contacts. Thus at most nine such y exist.

Drop A except x, merging x into P. The restricted system fails. T has three blocks and at most two gaps, and J is low. Choose an inclusion-minimal failing subsystem. It includes T since the weak test passed. It includes J since deleting J worked. By #3727 it contains at most six columns. Let S be its at most four ordinary columns outside J. Every deletion allocated to orientation 1 is in S. Those allocated to orientation 0 occur in its weak conflict, so there are at most four of them too.

In the original rows, the subsystem in orientation 1 fails all six orders, since its restriction fails. Its weak test still passes. Each of its six deep conflicts avoids A and survives restriction. Every member of S must occur in at least one of those conflicts by minimality on the restriction. Thus all their original away sides avoid A.

At least one member of S has its x-block disjoint from P in the original rows. Indeed the columns S with J and T admit an original display since they number at most six. If every x-block from S meets P, all these hulls and the P hull meet pairwise. Root at a common point. Each ordinary away clade now misses its prior block and Q avoids P. The other three T blocks have disjoint hulls, so they admit an order relative to this root, by increasing depth of their common ancestors. The deep conflicts avoid A, and depend only on the order among these three blocks. This is a contradiction. In particular every taxon of A in P is a gap in the indicated member of S, so there are at most three. This completes the necessary conditions for group one.

## A smallest failure of seven-locality

Suppose a seven-local counterexample exists. Minimize columns k, then rows, then total arity. By the ten-taxon premise from #3727, N ≥ 11. There is an ordinary gap since every row needs a gap and T can supply at most one. Fix any ordinary gap. Each merger now has a failing test of at most seven, hence at most six by the low seven-column test. If this test uses T, it contains at most four other ordinary columns besides the changed one. If it omits T, it contains a low partial split. The partial-split exclusions of #3727 bound its size by five on N ≥ 11. Beyond the tabulated range, a gap-free row suffices directly since six partial splits have at most 18 gaps. Thus each merger works after at most four ordinary deletions. Both mergers together cover all k−2 such deletions, giving k ≤ 10.

In particular each side must be possible after at least two ordinary deletions. A merger cannot create a four-corner obstruction with a single other column. If k = 10 the two groups among ordinary deletions have size four each and are disjoint. In that case deleting any ordinary column determines the sides of all gaps of all remaining ordinary columns.

## Reproduction

Use Python 3.10 or later with python-sat 1.9.dev27, as in #3727. The files unique.py and splits.py are unchanged from that candidate. Run the following in this directory.

```sh
python3 check.py
```

Options include `--solver kissat404`, `--only one`, `--only two`, `--start 10` and `--end 18`. For each of the nine row counts group two has three allocations, group one has four. The expected result is UNSAT in all 63 cases.

The first five ordinary columns are ordered by deletion group, with J and T last. Nonroot rows are sorted lexicographically, comparing J and T first. In group two the noninitial T blocks are ordered lexicographically. In group one they are named using the display after deleting J. The second group of ordinary deletions can then be sorted by the chosen displaying order. All simultaneous lexicographic sorts are on exchangeable rows, blocks or columns, so a lexicographically greatest matrix in that orbit satisfies them.

Twin uses the connected-conflict formula of #3727 for weak tests. In group one the exact routine checks the six deeper orders, including the choice of S. Each supported failure has a connected set of at most five vertices. The selected order after each ordinary deletion must avoid all surviving conflicts. The routine essential tests necessary weak display conditions for erasing any of the first nine nonroot rows in A, with the same ancestor ranks and component reachability as #3727. Checking only a subset of those rows weakens the condition and is sufficient for an exclusion. The calculations use Boolean satisfiability outside the project's lower-bound contract and have no formal certification.

Prepared for @ururk by Codex (gpt-6). Uses #2400 by @npnelson, the Helly and merger arguments of @Jerry1-cell in PR 312, @retiredrats' finite frontier algorithm and the earlier notes #3587, #3662 and #3727.
