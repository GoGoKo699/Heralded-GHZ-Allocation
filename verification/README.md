# Small allocation problems

Use Python 3.10 or newer from the repository root.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/check.py
```

For one through four triples the script generates random projective measurements, forms the **transposed** normalized effects, and tests the incremental entropy bound on every possible intersection mask. It also checks the total bit budget and the posterior sorting inequality. Floating-point tolerances allow roundoff at zero eigenvalues.

A second calculation enumerates every deterministic pair of one-bit reports for two slots with independent half losses. With one broadcast bit and no reports the expected exact yield is 0.25. A one-bit reporter with both masks can reach 0.4375. Separate one-bit reporters match 0.4375 in this small case. Each reports whether its first slot arrived. Use that slot when both say yes and otherwise select the second. With three slots, enumerating all pairs of one-bit encoders gives a strict gap to a joint two-bit report that always identifies an intact slot if one exists. The final line prints the joint asymptotic report threshold, about 0.811278.

These tests illustrate the [finite theorem](../science/allocation.md). No finite sampling of quantum measurements proves its converse, and the two-slot example does not establish the [asymptotic rate](../science/rates.md).
