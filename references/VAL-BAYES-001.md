# VAL-BAYES-001 · Event and catalog normalization checks

Run from the repository root with the documented NumPy and SciPy environment:

~~~sh
.venv/bin/python validation/numerical/VAL-BAYES-001.py
~~~

The driver reads VAL-BAYES-001.json beside the script and prints a JSON reproducibility record. The original run is VAL-BAYES-001-results.json in the same directory. It records software versions and SHA-256 hashes. Computations use deterministic summation and numerical quadrature without random draws.

**Finite state experiment.** Data have three categories (miss, soft, loud) and two source classes with probability rows \((.8,.18,.02)\), \((.2,.30,.50)\). Keep the last two categories. Two candidate populations have high-class fractions .25 and .75. Posterior recycling from a 50:50 interim prior recovers all three predictive masses for each population. Direct and selected prior/likelihood calculations agree on the high-class posterior for a loud outcome (.892857 for the first prior). Dividing only the likelihood by efficiency yields .675676. An *unconditioned* loud outcome has evidences .14 and .38; the evidence ratio with prior odds 1:3 yields posterior model probability .109375. Conditional detected-mark model comparison requires the selected prior model odds or catalog normalization appropriate to the experiment.

**Catalog.** For the ordered pair soft, loud at fixed \(N=2\), the two conditional masses are .240000 and .242840. The expected intrinsic count is assigned a normalized Gamma(shape=2, rate=1) prior. Independently integrating the Poisson detected-count mass times conditional mark probabilities returns joint catalog masses .0265542 and .0415272, matching the conjugate analytic expressions within relative tolerance \(10^{-11}\). Quadrature estimated absolute integration errors below \(7\times10^{-14}\). These are different observation protocols, so their unnormalized likelihoods need not coincide.

**Maximization.** At threshold 4 in unit Gaussian noise, quadrature over the two-dimensional Gaussian radial density yields .000335463. A fixed signed quadrature gives .0000316712. In the first driver run the default SciPy absolute quadrature tolerance gave relative error \(1.48\times10^{-10}\), failing the intended \(10^{-11}\) comparison. Setting explicit absolute \(10^{-16}\) and relative \(10^{-13}\) integration tolerances passed the original assertion. The analytic tail and test tolerance were retained. No stochastic, detector-data, or agent-performance claims follow from these checks.

**Interpretation.** Exact discrete enumeration and normalized-rate integration verify selected cases in BAYES-EVID-001, BAYES-RECYCLE-001 and BAYES-SELECT-001. Their proof under other conditions depends on the specified generative assumptions. The experiment is independently formulated; it does not reproduce the illustrative figures of Thrane and Talbot.

Portable evidence files: [Experimental configuration for VAL-BAYES-001](VAL-BAYES-001.json) · [Recorded results for VAL-BAYES-001](VAL-BAYES-001-results.json).
