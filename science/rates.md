# The cost of two separate reports

[Setup](README.md) · [Quantum allocation bound](allocation.md)

Throughout this page the slots are independent. In a slot $`X,Y`$ are independent arrival bits with means $`x,y`$ and $`S=XY`$. Write $`q=xy`$. All information quantities are in bits. The allowed broadcast rate is $`c\in[0,1]`$. Take the closure of attainable rates with hard alphabet-size budgets.

## A formula with no quantum optimization

Let $`Q`$ be a finite schedule independent of the flags. Given $`Q`$, choose arbitrary finite test channels $`P(U\mid X,Q)`$ and $`P(V\mid Y,Q)`$ independently. Generate a binary allocation $`T`$ from $`U,V,Q`$ by any stochastic rule. For separate report rates $`a,b`$ the Bell capacity is

```math
\begin{aligned}
R_{\rm sep}&=\sup \mathbb E[XYT],\\
I(X;U\mid Q)&\le a,\qquad I(Y;V\mid Q)\le b,\qquad
\mathbb E T\le c .
\end{aligned}
```

For a joint report of rate $`r`$, it is

```math
R_{\rm joint}=\max\{\Pr(S=T=1): I(S;T)\le r,\ \Pr(T=1)\le c\},
```

where $`T`$ is binary and the marginal of $`S`$ is fixed. The joint formula requires only the intersection mask. A fractional selection rule can be optimized by preferring larger posterior products in the separate case. A rule using less than the broadcast budget can always be padded with new selections independent of the input among the remaining zeros. This preserves the separate information bounds and cannot increase the joint information bound by data processing.

For example, using the full budget in the joint case, put $`z=\Pr(S=T=1)`$. At interior $`q,c`$ the answer is the largest $`z\in[qc,\min(q,c)]`$ with

```math
h_2(c)-q h_2(z/q)-(1-q)h_2((c-z)/(1-q))\le r.
```

Thus one scalar search suffices, since the left side is convex and minimized at independence.

## Converse

At block length $`n`$, replace the hub strategy in the upper bound by the posterior-best list of length $`m=\lfloor cn\rfloor`$. For a predetermined Bell target the possible difference in yield per slot vanishes by the approximate bound in [the allocation proof](allocation.md) when the output error vanishes. Let $`T_i`$ indicate list membership. Denote public coins by $`W`$ and separate reports by $`U,V`$. Independence of the two complete inputs and private coins gives conditional factorization of $`(X_i,U)`$ and $`(Y_i,V)`$ given $`W`$. For a uniform random position $`I`$ independent of everything, take $`Q=(I,W)`$. Because the coordinates are independent,

```math
n I(X_I;U\mid Q)=\sum_i I(X_i;U\mid W)
\le I(X^n;U\mid W)\le n a .
```

The second report obeys the analogous inequality. Selection depends only on $`U,V,Q`$. Its rate and score are exactly the allowed average list length per slot and normalized expected overlap of the list with the intersection. For any fixed block, public randomness can be reduced to a finite schedule here. Condition on it and average the finite vector of costs and yield, or approximate that average by finite mixtures and take closure.

For a joint report $`Z`$ the same argument uses $`I(S^n;Z\mid W)\le nr`$. Discarding the schedule after forming the selected bit gives $`I(S_I;T_I)\le I(S_I;Z,Q)`$ because the schedule is independent of the source. This proves the two upper bounds.

## Coding and concentration

Fix a finite test law with slack in all positive rate budgets, and use a deterministic schedule of roughly the prescribed proportions. For each schedule class Alice's monitor selects a codeword for $`U`$ jointly typical with its local $`X`$ string. Bob's monitor independently does the same for $`V`$ and $`Y`$. One pooled report per side suffices, since the class codebook sizes multiply. Here is the covering argument.

For a class of length $`N`$, generate codewords independently with the marginal product law of the auxiliary variable. For a typical input word, round the target conditional counts to integers within each input class, preserving zero probabilities. The conditional type has at least $`2^{N(H(U|X)-o(1))}`$ words and each has probability $`2^{-N(H(U)+o(1))}`$ under the marginal law as tolerances tend slowly to zero. These estimates follow from multinomial coefficients and Stirling's formula. Hence any fixed excess over the mutual information makes the probability of missing the type vanish. Atypical inputs themselves have vanishing probability. Averaging permits fixed codebooks. Zero-information channels can generate their auxiliary sequences by public randomness at no rate.

Separate successful coverings alone do not imply the right joint frequencies for arbitrary source pairs. Here the links are independent. Apply independent uniform permutations within each class before encoding and undo them at the hub. Conditional on each pair of local empirical counts, the two input-codeword arrays are independent and uniformly positioned. Each joint count is hypergeometric with variance at most $`N`$. Thus joint frequencies approach the product of the intended local laws. The permutations can be public or fixed by averaging. For the joint encoder the same single covering argument applies directly to $`S,T`$.

The hub samples the selection rule at each site using public coins. The empirical selected fraction and intact selected fraction converge in probability to their expectations by the preceding type argument and conditional concentration. If needed trim the selection to the hard budget and pad shorter records deterministically. Trimming removes only a vanishing fraction in probability. The [X-measurement protocol](allocation.md#attainment-and-costs) then supplies any strictly smaller predetermined rate with probability tending to one. On a shortage output a fixed state of the target size. Its contribution to unconditional trace distance vanishes.

Time sharing with a silent schedule approaches boundaries with positive budgets from inside. A zero downlink gives zero rate. A zero-rate monitor can be omitted by making its independent auxiliary a public coin. This also covers degenerate source probabilities by ignoring the deterministic masks.

## The price of full yield

Suppose $`0\lt x,y\lt1`$ and $`c=q`$. Full yield forces $`T`$ to agree with $`S`$ with probability tending to one. Indeed the mismatch probability is at most $`2(q-\mathbb E[ST])`$. A joint reporter therefore needs $`h_2(q)`$ bits per slot by binary Fano, and transmitting a compressed intersection mask suffices in the limiting sense.

For separate monitors, condition on $`Y=1`$. Then the target bit is $`X`$. The probability of error there is at most the unconditional error divided by $`y`$. Given the schedule, a decoder with just $`U`$ can simulate the other auxiliary from its known distribution conditional on $`Y=1`$, because this conditioning does not affect $`(X,U,Q)`$. It can then draw the same selection bit. Thus $`H(X\mid U,Q)\to0`$ and the first monitor must send at least $`h_2(x)`$ bits per slot in the limit. Interchanging the roles gives $`h_2(y)`$. Independent lossless compressions approach both rates. This argument is why a quantum hub cannot avoid the difference between knowing two reports and receiving their intersection.
