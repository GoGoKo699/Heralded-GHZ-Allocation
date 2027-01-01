# From heralds to a broadcast decision

Each of $`n`$ slots starts with a fresh state

```math
(|000\rangle+|111\rangle)/\sqrt2
```

shared by a hub, Alice and Bob. The hub keeps every qubit. Alice and Bob have binary arrival masks $`X^n,Y^n`$ independent of the quantum source. Missing qubits are traced out and locally flagged. Let $`S_i=X_{i}Y_{i}`$ indicate an intact triple. There is no phase noise or other entanglement supply.

## How much must each monitor report?

For correlated arrivals with full support, each monitor must send at least its conditional entropy to recover the full GHZ yield, and both asymmetric corner rates are attainable.

[Read the argument](correlated-reports.md) · [Check the example](../verification/check_correlated_reports.py)

## Order of operations

1. Classical monitors report the loss flags. In the separate model each sends a simultaneous message depending only on its local mask, its private coins and independent public coins. No prior coordination using the current masks or quantum systems is allowed. In the joint model a single reporter sees both masks.
2. Given the reports and public coins, the hub performs an arbitrary quantum operation on its whole register and sends one common classical record of at most $`m`$ bits. There is no further communication to or from the hub. At most $`2^m`$ possible records are allowed, including observable timing and other metadata.
3. The receivers can share their flags, reports and all classical information with one another. They have arbitrary local ancillas, collective local operations and classical communication (LOCC). They cannot send quantum systems. Receiver operations that do not influence the hub or reports can equivalently be delayed until now.

All budgets are worst case. There is no free channel from a quantum measurement to the reporting monitors. This matters because receiver-side steering changes the ensemble available to the hub.

## Results

**Finite expected yield.** Allow any law of the masks. For a fixed reporting rule including any public coins, write $`R`$ for all classical data available to the hub before its broadcast. For integer $`0\le m\le n`$ choose the $`m`$ sites of highest posterior score $`\Pr(S_i=1\mid R)`$. The optimal expected number of exact Bell pairs equals the expected sum of these scores. The number of output pairs is known to both receivers. Every branch counts. The [allocation proof](allocation.md) also gives a bound for approximate outputs.

**Asymptotic predetermined yield.** Take independent identically distributed slots and independent links within each slot. Write $`x,y`$ for the link survival probabilities and $`q=xy`$. A rate is achievable if a predetermined number of pairs per block at that limiting rate has unconditional trace distance to the Bell target tending to zero. For $`m=\lfloor nc\rfloor`$ and fixed report rates, the [rate formulas](rates.md) optimize a single-slot allocation over classical test channels. Variable-length success is not assumed for this result.

When $`0\lt x,y\lt1`$ and $`c=q`$, the full yield $`q`$ requires and suffices to have separate uplinks of rates $`h_2(x),h_2(y)`$, or a joint uplink of rate $`h_2(q)`$. These are closure values. With no reports the yield is $`cq`$ at every $`0\le c\le1`$. For example, if $`x=y=1/2`$, the demand that both ends survive cuts the supply of usable slots to a quarter. The gap in reporting costs comes from having to identify an intersection without a common encoder.
