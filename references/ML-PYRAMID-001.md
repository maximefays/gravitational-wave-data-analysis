---
id: ML-PYRAMID-001
title: Scale-dependent anchor assignment and multiresolution event selection
domain: machine-learning
status: analytically-checked
summary: Translate anchor matching into a duration-bandwidth acceptance region before
  attributing sensitivity to a multiscale model.
aliases:
- feature pyramid networks
- anchor assignment
- intersection over union
- dense detection
- multiscale receptive fields
prerequisites:
- ML-SEGMENT-001
related_concepts:
- ML-SEGMENT-001
- TF-ATOMS-001
sources:
- PAPER-LIN-FOCAL
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Scale-dependent anchor assignment and multiresolution event selection

A feature pyramid passes coarse, context-rich features to finer sampling grids through top-down paths and lateral connections. At each grid location and scale a dense detector scores candidate boxes with specified aspect ratios and regresses offsets. RetinaNet combines object-classification and box-regression heads over levels P3 through P7. A box anchor defines a family of candidate targets before any weights are learned. Loss assignment selects positive anchors using intersection over union (IoU), a geometric convention that need not track detectability.

Independent diagnostic: put a true axis-aligned time-frequency bounding box and a centered anchor at equal bandwidth and duration ratio q=T_candidate/T_true. Their IoU is min(q,1/q). For a required IoU τ the duration ratio must lie between τ and 1/τ even when perfectly centered. For equal durations T and shift Δt, IoU=(T−|Δt|)/(T+|Δt|) when the boxes overlap, requiring |Δt|≤T(1−τ)/(1+τ). A coarse grid can miss a short event because its anchor centers are too far apart. These bounds specify seconds and hertz through the axis units; a ratio alone contains no PSD or signal amplitude. Two crossing chirps can have the same box and different coherent energies. Conversely a faint long tail outside the annotation can change a box target without materially changing the detector likelihood.

Use the actual labeling and regression rule when interpreting this diagnostic; forced matches or alternate assignment policies alter the cutoff. Shared features and overlapping anchors imply dependent scores across scales. Counting high-scoring anchors as independent astrophysical events overstates exposure and multiplicity. Fix the complete duplicate suppression or clustering rule before calibrating the background. Image average precision and localization at a given IoU quantify a different operating point from recovered GW events at fixed false alarms per observing time.

**Evidence.** Manuscript §§3–4 and Fig. 3 on RetinaNet, pyramid scales and heads. The duration-grid constraints are derived for centered or equal-width axis-aligned boxes. [Inspected manuscript](https://arxiv.org/abs/1708.02002v2)
