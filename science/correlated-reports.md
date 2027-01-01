# How much must each monitor report?

Use the [allocation model](allocation.md) with independent slots but an arbitrary full-support distribution of the two arrival flags X and Y within each slot. Put q = Pr(XY = 1). The classical monitors send simultaneous reports. The hub has q broadcast bits per slot asymptotically. At full yield q, each individual rate in bits per slot obeys

```math
R_X\ge H(X\mid Y),\qquad R_Y\ge H(Y\mid X).
```

Both minima can be attained individually. The points (H(X|Y), H(Y)) and (H(X), H(Y|X)) are achievable in the closure. This leaves the minimum sum rate between them open.

### A forced arrival

By the [posterior list bound](allocation.md), an allocation list of size at most nq + o(n) must catch nq − o(n) intact positions in expectation at full yield. Equivalently its indicator T estimates the product string with vanishing mean bit error. Indeed, missed positions and wasted positions each have expected count o(n). The same conclusion holds for a predetermined output with vanishing trace error by the entanglement bound with its continuity correction.

Give the decoder Y in full and all independent random seeds. To estimate X at position i, set the ith Y flag to one, recompute the Y report, and use the ith bit of the resulting list. The X report stays fixed. Conditional on the X string, the other Y flags and the seeds, this decision is wrong only if the original product decision would be wrong on the branch with that Y flag equal to one. That branch has probability at least

```math
a=\min_x\Pr(Y=1\mid X=x)>0.
```

Thus the new mean error is at most the original mean error divided by a. Conditional binary Fano applied bit by bit and concavity bound the residual uncertainty of the X string by n times the binary entropy of this vanishing error. Before the X report it was nH(X|Y). The message length must cover the difference. Interchange the monitors for the other inequality.

### Achievability and the role of support

Send the Y string by typical-set compression. Assign X strings to random bins at rate H(X|Y) plus slack. For typical Y, the conditional typical set has size at most two to the power n times the conditional entropy plus a smaller slack in the exponent. The union bound on bin collisions tends to zero. Fix a good binning. Both reports can be produced simultaneously. Use the [intact-position protocol](rates.md) with the usual small yield backoff, measuring the hub in the X basis on the selected positions. Taking the backoff to zero proves the claim.

For a fair bit passed through a crossover channel with error e strictly between zero and one, either individual minimum is the binary entropy of e. At independence both are one. At zero crossover the forced branch can disappear, so the proof requires its support assumption. A monitor seeing both strings could simply compress their product at the binary entropy of q.

[Run the finite check](../verification/check_correlated_reports.py) · [Project home](../README.md)
