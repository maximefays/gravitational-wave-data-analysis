"""Fixed-response rank-one network score with a trial-specific sample covariance."""
import numpy as np


def rank_one_gain(response, covariance, data):
    """Return one |fᴴ C⁻¹ x|² / (fᴴ C⁻¹ f) per trial.

    Supply a fixed nonzero response (D,), finite observations (B,D) and
    positive-definite Hermitian coefficient covariances (B,D,D). D and B must
    be positive. Noise may be correlated across detectors. The single complex
    amplitude is unrestricted. An Exp(1) null law requires a known true
    covariance, zero mean and proper complex Gaussian noise.
    """
    response = np.asarray(response, dtype=np.complex128)
    covariance = np.asarray(covariance, dtype=np.complex128)
    data = np.asarray(data, dtype=np.complex128)
    if data.ndim != 2 or min(data.shape) < 1:
        raise ValueError("data must have nonempty shape (trials, detectors)")
    trials, detectors = data.shape
    if response.shape != (detectors,) or not np.any(response):
        raise ValueError("response must be a nonzero vector of shape (detectors,)")
    if covariance.shape != (trials, detectors, detectors):
        raise ValueError("covariance must have shape (trials, detectors, detectors)")
    if not all(np.isfinite(v).all() for v in (response, covariance, data)):
        raise ValueError("response, covariance and data must be finite")
    adjoint = covariance.conj().swapaxes(-1, -2)
    error = np.max(np.abs(covariance - adjoint), axis=(-1, -2))
    if np.any(error > 1e-12 * np.max(np.abs(covariance), axis=(-1, -2))):
        raise ValueError("covariance must be Hermitian")
    try:
        cholesky = np.linalg.cholesky((covariance + adjoint) / 2)
    except np.linalg.LinAlgError as error:
        raise ValueError("covariance must be positive definite") from error
    direction = np.broadcast_to(response, data.shape)
    whitened = np.linalg.solve(cholesky, np.stack((direction, data), axis=-1))
    unit = whitened[..., 0] / np.linalg.norm(whitened[..., 0], axis=-1, keepdims=True)
    return np.abs((unit.conj() * whitened[..., 1]).sum(axis=-1))**2


def paired_gains(response, off_source, data):
    """Score each x with a K-column off-source SCM and a K-column inclusive SCM.

    off_source has shape (B,D,K); data and response have shapes (B,D) and
    (D,). K >= D, and both scatter matrices must be positive definite. The
    mean is known zero. In both fits conjugate the second detector and divide
    by K. Use all K off-source columns first, then replace the last column
    with x. For the finite-K calibration each trial draws iid proper complex
    Gaussian vectors with one common covariance, including x.
    """
    off_source = np.asarray(off_source, dtype=np.complex128)
    data = np.asarray(data, dtype=np.complex128)
    if off_source.ndim != 3 or min(off_source.shape) < 1 or data.shape != off_source.shape[:2]:
        raise ValueError("expected off_source (trials, detectors, K) and data (trials, detectors)")
    if not np.all(np.isfinite(off_source)) or not np.all(np.isfinite(data)):
        raise ValueError("data and training columns must be finite")
    training_size = off_source.shape[-1]
    if training_size < off_source.shape[-2]:
        raise ValueError("the unregularized covariance requires K >= detector count")
    common = off_source[..., :-1]
    common_scatter = common @ common.conj().swapaxes(-1, -2)
    last = off_source[..., -1:]
    scored = data[..., None]
    independent = (common_scatter + last @ last.conj().swapaxes(-1, -2)) / training_size
    inclusive = (common_scatter + scored @ scored.conj().swapaxes(-1, -2)) / training_size
    return rank_one_gain(response, independent, data), rank_one_gain(response, inclusive, data)
