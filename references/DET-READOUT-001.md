---
id: DET-READOUT-001
title: Reconstructing strain from a controlled interferometer
domain: detector-response
status: verified
summary: Restore the displacement removed by differential-arm feedback and propagate amplitude and timing errors into calibrated strain.
aliases: [DARM, external differential arm length, DC readout, response calibration, photon calibrator]
prerequisites: [DET-RESP-001]
related_concepts: [DSP-PSD-001]
sources: [PAPER-AASI-2015]
verification: {source_checked: true, derivation_checked: true, numerical_tested: true, real_data_tested: false}
---

# Reconstructing strain from a controlled interferometer

A power- and signal-recycled Michelson with Fabry–Perot arm cavities senses differential displacement. Use the external differential arm length \(x_{\rm free}\) and reference arm length \(L\) to define equivalent strain \(d=x_{\rm free}/L\). The antenna projection is already part of this site observable. For orthogonal arms and an optimally oriented plus wave in the long-wavelength limit each arm changes by \(\pm Lh_+/2\). Taking the difference gives \(Lh_+\). Further division by two would miscalibrate the signal. Advanced LIGO's quoted 3994.5 m cavity length converts \(10^{-21}\) projected strain to \(3.9945\times10^{-18}\) m. [Aasi et al., Table 1 and Sec. 4.9](https://dcc.ligo.org/LIGO-P1400177/public)

**Closed loop, one Fourier bin.** Adopt negative feedback and put any known delay in the transfer functions. If the sensing response is \(C\) counts/m and the feedback path \(K\) m/count, \(e=C(x_{\rm free}-Ke)\) for digitized error \(e\). Hence \(d=(C^{-1}+K)e/L\). With a separately recorded actuator drive, add its signed, calibrated motion to \(C^{-1}e\). For zero feedback the residual suffices. Large loop gain suppresses it, so omitting the control channel can give a large amplitude error. Near a sensing zero an unconstrained inverse amplifies readout noise. Both paths must represent the same detector epoch, sampling delay and sign.

**Propagate response errors.** Under the transform with kernel \(e^{-2\pi ift}\), delaying a strain record by \(\delta t\) multiplies its Fourier amplitude by \(e^{-2\pi if\delta t}\). A pure delay leaves the auto PSD invariant, yet it rotates an intersite cross spectrum and the template overlap. At 1 kHz, 16 microseconds is 5.76 degrees of phase. A real gain error \(g\) multiplies strain amplitude by \(1+g\) and its PSD by \((1+g)^2\). The 2015 instrument paper gives design requirements. Obtain epoch-specific response, quality flags and calibration uncertainty for measured strain. [Aasi et al., Sec. 4.9](https://dcc.ligo.org/LIGO-P1400177/public)

## Analysis workflows

- [Condition calibrated strain and preserve the search response](methodology/DETECTOR-CONDITIONING.md)
