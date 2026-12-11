# VAL-BURST-CONSTRAINTS-001 · Network constraints, ranking and sky selection

Nine checks compare prescribed real, whitened detector coordinates with independent projection, quadrature and angular-maximization calculations. At the single-pixel stage use a fixed three-detector response with columns \(e_1\) and \(e_2/4\). Its alignment factor is \(1/16\). For the data \((1,1,0)\), doubled gains are 2 (unrestricted), 1.0625 (soft) and 1 (hard, geometry cutoff 0.1). The response itself has rank two throughout. [Constraint likelihood](https://arxiv.org/abs/gr-qc/0508068v2)

## Fixed-cut false alarms

The threshold 9.210340 is the upper 1% point for two real unit Gaussian coordinates. For a quadratic with weak weight \(w\), condition on the polar angle \(\phi\) of those coordinates. Their squared radius is independently \(\chi^2_2\), so the survival at \(t\) is the angular mean of \(\exp[-t/(2(\cos^2\phi+w\sin^2\phi))]\). At \(w=0\) the one-degree chi-square survival supplies the endpoint directly. All rows use the same 100,000 independent noise draws.

| Weak weight | Predicted crossing probability | Crossings | Exact pointwise 95% interval |
|---:|---:|---:|---:|
| 1 | 1.0000% | 988 | 0.928%–1.051% |
| 1/16 | 0.2493% | 247 | 0.217%–0.280% |
| 0 | 0.2407% | 234 | 0.205%–0.266% |

## Direction-dependent regularization

For a synthetic local response family let the weak column have \(\theta\)-derivative \(e_3/2\) at the evaluation point and all other derivatives be zero. In response coordinates the variability metric is \(\mathrm{diag}(0,4)\). With \(\alpha=1\), scaling the same data direction \((1,1,0)\) by four raises the weak fraction of squared fitted response from 1.493% to 37.873%. A dense independent maximization over 65,536 directions agrees with the leading-eigenvalue penalized optimum within \(2\times10^{-9}\). A nonsingular change of polarization coordinates preserves both scores and the fitted detector vector. Candidates \((0,4,0)\) and \((3,0,0)\) reverse order between the preprint's two final-score conventions. [Mohanty et al., p. 8](https://arxiv.org/pdf/gr-qc/0601076v1#page=8)

For the 2008 fixed regulator \(\delta=1/4\), the weak gain on unit weak data is 0.2. The augmented ridge fit gives a polarization amplitude of 0.8. The waveform chosen by Eq. (13) gives 0.422291 and reaches gain 0.2 when evaluated in the original unpenalized functional. Two algebraic sky hypotheses with response planes spanned by \((e_1,e_3)\) and \((e_2,e_3)\) assign gains \((9,0)\) and \((0,4)\) to the same two pixels. They test the order of sums and maxima in Eqs. (17)–(18). The individually maximized trigger sum is 13 and the largest common-sky score is 9. The example uses specified response planes and makes no assumption that these are two directions of a particular observing network. [cWB regulator and search](https://arxiv.org/abs/0802.3232v2)

Run the repository command `.venv/bin/python validation/numerical/VAL-BURST-CONSTRAINTS-001.py`. Use `--output` and a filename to rerun separately. The configuration records seed, design, noise count, cut and acceptance floor. The result records environment, input hashes, pointwise binomial tests, measurements and tolerance controls. Neither an efficiency comparison at equal event rate nor a public-strain analysis was performed.

Portable evidence files: [Study design and reproducible settings](VAL-BURST-CONSTRAINTS-001.json) · [Recorded checks and numerical comparisons](VAL-BURST-CONSTRAINTS-001-results.json).

**Reproduction scope.** The portable evidence files document the reported study. Run the instructions from the development checkout for the original environment, study driver and any external inputs. [Bundled artifacts](experiments.md)
