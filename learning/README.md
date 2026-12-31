# A reading map for heralded GHZ distribution

## Start here

[Mark M. Wilde, From Classical to Quantum Shannon Theory (5 December 2021)](https://www.markwilde.com/qit-notes.pdf), Sections 2.1 and 11.8, especially Theorem 11.8.1, is the educational starting point. Data compression explains the report rate. Monotonicity of quantum relative entropy controls which coherence survives erasure.

Wilde's data-compression example assigns a probability law to a source string. Here each monitor sees its own arrival string. A lossless description is one option, but the hub needs only a list of promising slots. This is why the relevant test variable is a binary selection, with a cost in mutual information.

For the quantum half of the argument take the two states in the relative entropy theorem to be a virtual register state and its fully dephased version. The same decoding operations act on both. One comparison state stays separable throughout. This step gives an upper bound before any protocol is chosen.

Twelve milestones connect GHZ phases, heralded losses and the two classical links. The next eighteen explain why a quantum optimization becomes a list selection problem and why the reporting arrangement matters. The map organizes the ideas needed to follow the [scientific account](../science/README.md). The linked proofs give the technical details.

## Background and preliminaries

### M01 What information is shared by one GHZ state?

Read the two components as a common binary label in coherent superposition. Each party alone has a maximally mixed qubit.

[Model](../science/README.md) · [Background reading](https://www.markwilde.com/qit-notes.pdf)

### M02 How does a single broadcast release a Bell pair?

Project the hub onto an X eigenstate and see that one reported sign specifies the necessary phase correction.

Builds on M01. [Finite allocation](../science/allocation.md) · [Background reading](https://www.markwilde.com/qit-notes.pdf)

### M03 What is lost when one receiver misses a qubit?

A trace over one copy of the binary label removes off-diagonal terms in that label. Receiver knowledge of the loss cannot restore them.

Builds on M01, M02. [Finite allocation](../science/allocation.md) · [Background reading](https://www.markwilde.com/qit-notes.pdf)

### M04 Why do both arrival bits matter?

The product of the two flags indicates whether a release can succeed. Knowing one's own flag does not generally determine that product.

Builds on M03. [Model](../science/README.md) · [Background reading](https://www.markwilde.com/qit-notes.pdf)

### M05 Who knows what before the broadcast?

Separate two independent monitors from one with access to both records. The input data are classical flags and the hub gets no quantum measurement reports.

Builds on M04. [Model](../science/README.md) · [Background reading](https://www.markwilde.com/qit-notes.pdf)

### M06 What counts as a message?

Count the number of possible observable records including timing. A fixed bit budget bounds the entropy of the hub's whole message.

Builds on M02, M05. [Model](../science/README.md) · [Background reading](https://www.markwilde.com/qit-notes.pdf)

### M07 What is a known variable yield?

Distinguish extracting a random number of perfect pairs from approximating a specified fixed number. Failures are counted in both models.

Builds on M02, M03. [Model](../science/README.md) · [Background reading](https://www.markwilde.com/qit-notes.pdf)

### M08 How can an operator encode correlated labels?

Expand the isometry that maps each binary word to two copies of that basis word. Its action on coherences produces a maximally correlated subspace.

Builds on M01. [Finite allocation](../science/allocation.md) · [Background reading](https://www.markwilde.com/qit-notes.pdf)

### M09 Why choose dephasing for comparison?

The fully dephased label state becomes a convex combination of product strings under the copying isometry. LOCC preserves separability of that comparison.

Builds on M08. [Finite allocation](../science/allocation.md) · [Background reading](https://www.markwilde.com/qit-notes.pdf)

### M10 Which entropy is monotone through processing?

Apply relative entropy to an actual state and its diagonal comparison, with the same channel acting on both. A difference of ordinary entropies describes the input divergence.

Builds on M09. [Finite allocation](../science/allocation.md) · [Background reading](https://www.markwilde.com/qit-notes.pdf)

### M11 What does compression preserve?

Compare the bit length of a report to the mutual information it supplies about flags at a typical location. Useful information can be smaller than the entire mask entropy.

Builds on M04, M05. [Rates](../science/rates.md) · [Background reading](https://www.markwilde.com/qit-notes.pdf)

### M12 How can two separate rate constraints affect a quantum target?

Identify the two jobs. The broadcast releases coherence and the advance reports help aim that release toward the intersection.

Builds on M06, M07, M10, M11. [Model](../science/README.md) · [Background reading](https://www.markwilde.com/qit-notes.pdf)

## The argument and its consequences

### M13 Why does a collective measurement yield a transposed effect?

Expand the GHZ superposition over all labels and trace out the measured hub. Normalize the effect with its trace and keep its probability separate.

Builds on M08, M12. [Finite allocation](../science/allocation.md)

### M14 How can all loss patterns use the same virtual state?

First dephase every incomplete position and only then discard the missing systems. The hub outcome probabilities do not depend on these choices at a fixed report.

Builds on M03, M13. [Finite allocation](../science/allocation.md)

### M15 Why can an overlap test count Bell pairs?

Bound the success of a separable comparison by the inverse Schmidt dimension. Apply classical relative entropy after the branch and test records.

Builds on M07, M09, M10. [Finite allocation](../science/allocation.md)

### M16 How can coherence be budgeted by coordinate?

Dephase in one fixed order. The total entropy increase telescopes and each step is worth at most one bit.

Builds on M10, M14. [Finite allocation](../science/allocation.md)

### M17 Why is one order valid for every set of surviving sites?

View a single increase as a relative entropy. Dephasing extra sites first can only decrease it by data processing.

Builds on M16. [Finite allocation](../science/allocation.md)

### M18 How much can the hub spend across all sites?

Use the maximally mixed average effect and the entropy of the classical outcome. A measurement with many coherent coordinates still has a single total budget.

Builds on M06, M13, M16. [Finite allocation](../science/allocation.md)

### M19 What determines the value of an allocation?

Condition on the entire report, then average over losses. The coefficient of each fractional bit is the posterior probability of both receivers having that slot.

Builds on M15, M17, M18. [Finite allocation](../science/allocation.md)

### M20 Why do fractional weights give no extra yield?

Exchange a lower score for a higher unfilled one. An integral budget therefore selects a list of sites.

Builds on M19. [Finite allocation](../science/allocation.md)

### M21 Where does the finite bound become physical?

Release only the chosen sites by X measurements. Compare two and three slots to see why a separation between reporting arrangements need not occur at every small size.

Builds on M02, M20. [Finite checks](../verification/README.md)

### M22 How can one random position describe a whole message?

Condition on the position and public coins. Independence across slots bounds its average information by the number of bits per slot.

Builds on M11, M19. [Rates](../science/rates.md)

### M23 What changes when the reports are simultaneous?

Given the public schedule, the two flag-and-report pairs remain independent. Joint knowledge of the flags would invalidate that factorization.

Builds on M05, M22. [Rates](../science/rates.md)

### M24 Why can the combined reporter target only an intersection?

The score uses the two flags only through their product. Applying data processing to a selected coordinate yields a binary rate-distortion problem.

Builds on M04, M22. [Rates](../science/rates.md)

### M25 How can separate codebooks meet both information limits?

Use conditional type counts to estimate the chance of finding a compatible auxiliary word. A slight rate excess covers typical flag strings.

Builds on M11, M23. [Rates](../science/rates.md)

### M26 How can two typical encodings align incorrectly?

Local counts alone do not fix their joint frequencies. Independent within-class permutations give hypergeometric concentration for independent sources.

Builds on M25. [Rates](../science/rates.md)

### M27 How is an exact broadcast limit enforced?

Trim or pad the selected list. Concentration makes a shortage of a slightly smaller fixed Bell target improbable, and failures remain in the output.

Builds on M07, M21, M26. [Rates](../science/rates.md)

### M28 When does the selection bit become a lossless intersection report?

At a downlink equal to the intact fraction, an optimal yield leaves no room for false selections. The two opposite mismatch rates must vanish.

Builds on M24, M27. [Rates](../science/rates.md)

### M29 Why must each reporter learn its own flag almost perfectly?

Condition on the other link arriving. Its report can then be simulated independently given the schedule. The remaining message must predict the local arrival bit.

Builds on M23, M28. [Rates](../science/rates.md)

### M30 What does separating the two monitors cost?

Recover the two one-bit reports versus the entropy of a single quarter-probability event at half survival. Keep the no-steering and prescribed-output assumptions in the comparison.

Builds on M12, M20, M27, M29. [Model](../science/README.md)
