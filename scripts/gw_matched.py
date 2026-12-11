"""Fixed-time, fixed-phase, real-amplitude Gaussian filtering. IMPL-MATCH-001.

The final axis contains a real, regularly sampled, rectangular strain record.
PSD ordinates on the rFFT grid have units strain^2/Hz. DC and even Nyquist
are discarded. Values at discarded bins are immaterial. No frequency search,
taper, PSD estimation or implicit trigger selection is performed.
"""
import numpy as np


def interior_coordinates(series, fs, psd):
    """Return real, dimensionless noise coordinates of shape (..., 2*K).

    K counts strictly positive, non-Nyquist bins. Each physical coefficient
    rfft(series)/fs is weighted by sqrt(4*df/S), then split into real/imag parts.
    Under the known circulant Gaussian model retained noise coordinates are iid
    standard normals. A dot product equals the one-sided noise inner product.
    """
    series = np.asarray(series)
    psd = np.asarray(psd)
    if np.iscomplexobj(series) or np.iscomplexobj(psd):
        raise ValueError("strain samples and one-sided PSD must be real")
    if series.ndim < 1 or series.shape[-1] < 3 or not np.isfinite(series).all():
        raise ValueError("finite real series of at least three samples required")
    if not np.isscalar(fs) or not np.isrealobj(fs) or not np.isfinite(fs) or fs <= 0:
        raise ValueError("sampling frequency must be finite and positive")
    n = series.shape[-1]
    if psd.shape != (n // 2 + 1,):
        raise ValueError("PSD must match rFFT grid of the time series")
    keep = slice(1, (n + 1) // 2)
    if not np.isfinite(psd[keep]).all() or np.any(psd[keep] <= 0):
        raise ValueError("retained PSD bins must be finite and positive")
    spectrum = np.fft.rfft(series, axis=-1)[..., keep] / fs
    scaled = spectrum * np.sqrt((4 * fs / n) / psd[keep])
    return np.concatenate((scaled.real, scaled.imag), axis=-1)


def matched_snr(data, template, fs, psd):
    """Signed SNR for a prescribed real template. Output shape is data.shape[:-1]."""
    data, template = np.asarray(data), np.asarray(template)
    if template.ndim != 1 or data.shape[-1:] != template.shape:
        raise ValueError("data and one-dimensional template must share time length")
    h = interior_coordinates(template, fs, psd)
    norm = np.linalg.norm(h)
    if norm == 0:
        raise ValueError("template must have positive norm in the retained band")
    return interior_coordinates(data, fs, psd) @ (h / norm)


def twice_f(data, templates, fs, psd, rcond=None):
    """Return (2F, rank) for unconstrained *real* amplitudes at fixed intrinsic parameters.

    templates is (p, N), data is (..., N), and 2F has shape data.shape[:-1].
    Rank uses singular values larger than rcond times the largest. Positive
    truncation above numerical precision explicitly changes the fitted space.
    Reuses the same basis for all data rows. Factorization O(K*p*min(K,p))
    and projection O(K*r) per row, with K retained complex bins and rank r.
    """
    data, templates = np.asarray(data), np.asarray(templates)
    if templates.ndim != 2 or not templates.shape[0] or data.shape[-1:] != templates.shape[-1:]:
        raise ValueError("templates must be a nonempty (p, N) array matching data")
    basis = interior_coordinates(templates, fs, psd)
    if rcond is None:
        rcond = np.finfo(float).eps * max(basis.shape)
    if not np.isscalar(rcond) or not np.isrealobj(rcond) or not np.isfinite(rcond) or rcond < 0:
        raise ValueError("rcond must be nonnegative and finite")
    _, singular, vh = np.linalg.svd(basis, full_matrices=False)
    rank = int(np.sum(singular > rcond * singular[0]))
    coefficients = interior_coordinates(data, fs, psd) @ vh[:rank].T
    return np.sum(coefficients**2, axis=-1), rank
