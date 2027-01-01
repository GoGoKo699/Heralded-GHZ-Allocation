# Which GHZ triples should a hub use?

A hub shares one GHZ state per time slot with two receivers. Each receiver knows which of its own qubits arrived. Before sending a single broadcast, the hub can get short reports from their loss detectors. How much do those reports buy?

**A collective measurement on the hub's entire register cannot beat spending one bit on each of the most promising slots.** With an integer broadcast budget and a prescribed reporting rule, this holds even for the expected number of exact Bell pairs in a finite block. Ranking is by the conditional probability that **both** qubits arrived, given the reports.

Suppose each receiver independently gets half its qubits on average, and the broadcast budget is one bit per four slots. The full yield is one Bell pair per four slots. Approaching it has sharply different costs.

| How the flags reach the hub | Minimum asymptotic report cost for full yield |
| --- | --- |
| Separate simultaneous reports | 1 bit per receiver per slot |
| One report with both loss records available | About 0.8113 bits total per slot |

With no reports, the same broadcast budget gives only one Bell pair per sixteen slots. These rates count all supplied triples. The uplinks carry only classical loss information and cannot be used to steer the hub's quantum system.

## How much must each monitor report?

For correlated arrivals with full support, each monitor must send at least its conditional entropy to recover the full GHZ yield, and both asymmetric corner rates are attainable.

[Read the argument](science/correlated-reports.md) · [Check the example](verification/check_correlated_reports.py)

Run `python3 verification/check_correlated_reports.py` from the repository root.

## Read and reproduce

[Setup and results](science/README.md) · [Finite allocation theorem](science/allocation.md) · [Separate and joint report rates](science/rates.md) · [30 milestones](learning/README.md) · [Literature](references/README.md) · [Reading guide](llms.txt)

Run `python3 -m pip install -r verification/requirements.txt` and then `python3 verification/check.py`. See the [verification guide](verification/README.md) for the finite instances.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
