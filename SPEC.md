# Numerical option lab

Compare numerical pricing methods under a fixed non-dividend GBM. NumPy, SciPy, Numba and Streamlit. No real chain or trading features.

## Acceptance and self-review

* European put and call Black–Scholes functions. Validate the published 2.1334 call case from [Haug via QuantLib](https://raw.githubusercontent.com/lballabio/QuantLib/master/test-suite/europeanoption.cpp) and put-call parity. Compare European puts by Numba CRR tree, implicit finite differences and discounted simulation with standard errors. Display signed error, resolution and runtime. Check convergence without assuming monotone errors.
* American put by early exercise tree and Longstaff–Schwartz with separate training and evaluation paths. Compare against tree and immediate exercise. Price arithmetic Asian and down-and-out puts with the same discrete monitoring and zero rebate. Verify payoff ordering, barrier breach, numerical bounds, reproducibility and malformed inputs. Explain why monthly exercise and monitoring differ from continuous exercise. Exclude JIT from warmed benchmark and preserve actual percentiles on populated data.
* SQLite for numeric settings. Test locks, stale saves, recovery, keyboard controls, real launcher restart, mobile width, light and dark themes. Ship locked local runtime and packages, source ZIP with repeatable hashes and scanned dependencies. Clean Windows tests including offline installation. macOS pending execution. Fast target 60 seconds.
* Regression overfitting and noisy comparisons can make a poor policy look accurate. Keep random streams separate and show uncertainty. A discrete-barrier price does not claim continuous monitoring.
