# REVIEW-044 · Published evidence on the signal-dependent variance

The arXiv history lists v1 on 29 April 2006 and v2 on 1 May 2006. The revision note identifies a corrupted figure. The later typeset journal article still prints the same signal-index contraction as arXiv v2. The prior review collated both displays and produced a coherent three-detector counterexample. [Version history](https://arxiv.org/abs/gr-qc/0605002) · [Journal record](https://doi.org/10.1103/PhysRevD.74.082005) · [Edition-specific derivation](REVIEW-CHATTERJI-44.md)

## Correction and forward citation search, 11 December 2026

| Scope | Search and outcome |
|---|---|
| Crossref deposited relations | The inverse update query on DOI 10.1103/PhysRevD.74.082005 returned zero records. [Reproducible query](https://api.crossref.org/works?filter=updates%3A10.1103%2FPhysRevD.74.082005&rows=5) |
| INSPIRE forward citations | The original is record 715612. Retrieved the 137 indexed citing titles and available abstracts. The title query for erratum, corrigendum or comment returned zero. Screening for “erratum”, “corrigendum”, “variance of”, “equation (44)” and “correcting an error” found no title/abstract match. [Citing records](https://inspirehep.net/api/literature?q=refersto%3Arecid%3A715612&size=200&fields=titles%2Carxiv_eprints%2Cdois%2Cabstracts) |
| Targeted text search | Queried combinations of the title, author, Eq. (44), variance, incoherent null energy, comment, erratum and correction. The related X-Pipeline paper describes the auto/cross decomposition and veto starting at Eqs. (2.39)–(2.42). Those equations address candidate selection rather than the conditional signal variance. [Sutton et al.](https://arxiv.org/abs/0908.3665) |

No located author response, publisher notice or subsequent paper specifically adjudicates the printed contraction. Citation coverage and keyword screening cannot exclude an unindexed response or a relevant statement buried in a citing paper. This pass used public records only.

## Cross-check using a published characteristic function

Al-Naffouri et al. analyze a white circular complex normal vector with deterministic mean and a Hermitian quadratic form in Eq. (1). The transform factor in Eqs. (19)–(23) applies to an indefinite matrix, as required for the energy difference. In an eigenbasis of the energy matrix, write the eigenvalues as λᵢ and the signal coordinates as hᵢ. Substitution of the real moment-generating parameter near zero gives a log transform equal to the sum of −log(1−sλᵢ) + sλᵢ|hᵢ|²/(1−sλᵢ). The second derivative at zero is Σᵢ λᵢ²(1 + 2|hᵢ|²). This reproduces the project variance tr(B²) + 2‖Bg‖² for one independent bin, including negative eigenvalues. [Al-Naffouri et al., Eqs. (1), (19)–(23)](https://faculty.kfupm.edu.sa/EE/naffouri/publications/Indefinite_Quad_Form_TCOM_2016.pdf#page=3)

For the coherent example the eigenvalues are 2/3, −1/3 and −1/3. The signal has squared norm two and lies wholly in the −1/3 eigenspace. The published transform therefore yields 6/9 + 4/9 = 10/9. Its application here is a project calculation. External adjudication specific to Chatterji Eq. (44) remains outstanding.
