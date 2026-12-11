# VAL-GURSEL-001 · A three-site residual and a timing-mirror counterexample

The three signed response minors give the same fixed-sky residual as whitened waveform reconstruction. They also show how two mirror sky directions can predict identical strains in all three instruments. This check covers the unfiltered algebra on pp. 3892–3896 of the scanned journal edition. The numerical arrays use normalized strain units. [Gürsel & Tinto (1989)](https://doi.org/10.1103/PhysRevD.40.3884)

## Weighted amplitude fit

For a real three-by-two response with rows \((1,0),(0,1),(1,1)\), the cofactor vector is \(k=(-1,-1,1)\). Set \(C=\operatorname{diag}(1,4,9)\) and observe \(d=(1,2,6)\). The closure is 3 with variance 14, giving dimensionless null energy \(9/14\). The constrained optimum residual is \(3Ck/14\). The existing network SVD gives polarizations \((17/14,20/7)\) and null energy 0.6428571428571431.

## Two physical directions with equal delays

Place three sites on a sphere's equator at longitudes 0°, 90° and 180°. Each site has orthogonal, tangent arms. Their first arms are oriented 0°, 30° and 45° north of local east. The second arms are rotated by +90° in those tangent planes. The plane wave propagation vectors \((0.36,0.48,\pm0.8)\) agree on both independent baselines. Their two differential arrivals are 0.12 and −0.72 in units of site radius divided by light speed. We compare these predetermined directions after exact time alignment and choose unit site covariance.

For each direction form the detector tensors and contract them with both polarization tensors. The response matrices each have rank two, while their concatenation has rank three. Their cofactor vectors \(k_A,k_B\) are normals to distinct planes. The normalized cross product of those normals is a shared strain vector \(s\). The source is constructed in that direction in detector space by design. The SVD and separate least-squares calculations then check the predictions.

| Fixed pulse design | True-branch null energy | Mirror-branch null energy |
|---|---:|---:|
| \(s g(t)\), one common profile on the intersection | \(6.32\times10^{-33}\) | \(2.28\times10^{-33}\) |
| One independent time sample for each polarization at the true direction | \(3.85\times10^{-33}\) | 0.5927753 |

For the first row the amplitudes multiplying \(g\) in the two polarization bases are approximately \((-2.39657,0.01988)\) and \((1.05245,-1.41385)\). They reconstruct the same three site strains within \(2.23\times10^{-16}\). Because the delay differences coincide, equality extends to the original unaligned records up to the arbitrary common time origin. For the second row, two independent profiles span the true plane and thus cannot both belong to the distinct mirror plane. The test compares fixed noiseless fits; false-alarm probabilities, sky-search efficiencies and localization precision require separate calibration.

Run `.venv/bin/python validation/numerical/VAL-GURSEL-001.py` from the repository root. Add `--output` with a different filename to preserve the recorded result. All ten checks passed. The configuration, absolute tolerance, environment, code hashes and numerical residuals are recorded. The calculation uses no random draws.

Portable evidence files: [Detector geometry, waveforms and numerical tolerances](VAL-GURSEL-001.json) · [Timing, reconstruction and null residuals](VAL-GURSEL-001-results.json).

**Reproduction scope.** The portable evidence files document the reported study. Run the instructions from the development checkout for the original environment, study driver and any external inputs. [Bundled artifacts](experiments.md)
