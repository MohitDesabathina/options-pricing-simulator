# Options Pricing Simulator

Compare analytical, tree, finite-difference and Monte Carlo option prices. A separate barrier experiment reuses simulated paths to isolate the effect of checking a barrier more frequently.

[Implementation](engine.py) · [Tests](tests/test_monitoring.py) · [Specification](SPEC.md) · [Screenshot](docs/light.png) · [CI runs](https://github.com/MohitDesabathina/options-pricing-simulator/actions/workflows/ci.yml)

[Regression test](https://github.com/MohitDesabathina/options-pricing-simulator/blob/2bb571607efb6669e7eaf9de9b3eaf6cc47e7bd0/tests/test_monitoring.py#L6) · Four paths touch the barrier at different times. The observation schedule determines which touches count.

> **Project history.** Published on GitHub in December 2026. The commit history includes reconstructed milestones. [Development notes](STATUS.md) explain the dates and the scope of the tests.

Compare discrete monitoring at maturity, twice yearly, quarterly and monthly. Every schedule also checks inception. Removed value and paired standard error use the same discounted test payoffs as the monthly put. CSV includes scenario settings. No continuous monitoring correction or rebate is assumed. Unchanged inputs reuse the current session result and its original timings.

## Local installation

On Windows x64 run setup.bat online then run.bat. Open http://127.0.0.1:8820/ and stop with Ctrl+C. Run verify.bat fast or verify.bat full. For macOS use sh setup.sh online, sh run.sh and sh verify.sh full. Both macOS targets are unverified and depend on compatible wheels. Full checks require Chrome and Node 24.22.3 on PATH for the DevTools pipe. No Node package installation is needed.

For offline setup copy .tools/cache/runtime and .tools/cache/wheels from a verified installation on the same platform into matching paths in a fresh extraction and pass offline to setup. Setup verifies the archive before extraction, builds a virtual environment and installs from a hash-locked wheel cache. Run the PowerShell 7 release script from the project directory with -Online for clean source checks. It retains fresh installations, stage logs and hashes under .runtime.

Only save synthetic settings. Settings live in .runtime/scenario.db. Keep the loopback server private. Anyone with local access can modify settings. If a save conflicts, reload before retrying. Preserve a damaged settings file and use a fresh directory for recovery.

## Experiment

Change spot, volatility, rate or barrier. All contracts are puts on a non-dividend asset with annualized continuous rates, strike 100 and one year to expiry. Each level doubles steps or paths. Tree size is steps, implicit size is time steps with four times as many spatial intervals, Monte Carlo size is terminal draws. Error is price minus analytic. Time includes the numerical call and excludes tree compilation. The 512-step American tree allows early exercise at every node. LSM fits quadratic continuation on in-the-money training paths and tests it on separate draws. Asian uses twelve month-end fixes. The down-and-out has zero rebate and thirteen checks including inception.
