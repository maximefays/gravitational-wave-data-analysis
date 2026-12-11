---
id: FAIL-GRAM-ENDPOINT-001
title: Ignoring the gap to a measured operator's null space
summary: An artificial endpoint in a singular-vector perturbation bound can conceal complete rotation into the null space.
sources: [PAPER-YU-DAVIS-KAHAN]
related_concepts: [RMT-GRAM-GAP-001, RMT-GAP-001, NET-RECON-001]
---

Compare \(A=\operatorname{diag}(10,1,0)\) with \(\widehat A=\operatorname{diag}(10,0,1)\) on the same real coordinates. Selecting the second right singular vector gives \(e_2\) and \(e_3\) and hence sine distance one. The population gap above is 99 in squared units and the gap below is one. Treating the first zero as a fictitious minus-infinity endpoint in the squared spectrum makes the denominator 99 and the printed bound \(42/99\). The rank of the target operator stayed two, so testing rank alone misses the problem.

Inspect \(A^HA\) for right directions and \(AA^H\) for left directions, including each zero eigenvalue. Use the actual boundary gap and an error bound with the same squared units. This can leave a weak direction uncertified even for a response with a very large leading singular value. The counterexample concerns arXiv v1 Theorem 4 and journal Theorem 3 p. 320. Independent author adjudication remains open. [Journal rendering](https://www.statslab.cam.ac.uk/~rjs57/Biometrika-2015-Yu-315-23.pdf)
