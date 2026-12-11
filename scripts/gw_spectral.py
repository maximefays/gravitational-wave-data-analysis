"""Finite real-DFT spectral conventions for DSP-PSD-001 and DSP-WHITEN-001.

Arrays use time or rFFT frequency on the last axis. PSD ordinates are folded
bin densities (strain²/Hz). DC and an even-length Nyquist are undoubled.
No detrending, taper, bandpass, clipping or PSD estimation is implicit.
"""
import numbers
import numpy as np


def folding_factors(n):
    """Return multiplicities for the nonnegative frequencies of n real samples."""
    if isinstance(n, bool) or not isinstance(n, numbers.Integral) or n < 2:
        raise ValueError("n must be an integer >= 2")
    factors = np.full(n // 2 + 1, 2.0)
    factors[0] = 1.0
    if n % 2 == 0:
        factors[-1] = 1.0
    return factors


def _real(values, name):
    values = np.asarray(values)
    if np.iscomplexobj(values) or values.ndim == 0:
        raise ValueError(f"{name} must be a real array")
    result = np.asarray(values, dtype=float)
    if not np.all(np.isfinite(result)):
        raise ValueError(f"{name} must be finite")
    return result


def _rate(fs):
    if not np.isscalar(fs) or not np.isrealobj(fs) or not np.isfinite(fs) or fs <= 0:
        raise ValueError("fs must be a finite positive sampling rate in Hz")


def _spectrum(psd, n, fs):
    _rate(fs)
    factors = folding_factors(n)
    psd = _real(psd, "psd")
    if psd.shape != factors.shape or np.any(psd < 0):
        raise ValueError("psd must be nonnegative and match the rFFT grid")
    return psd, factors


def periodogram(samples, fs, window=None):
    """One-sided PSD of each (..., n) record in strain²/Hz, no mean removal.

    Returns (..., n//2+1). The optional real length-n window is normalized
    by its energy; integrating the PSD yields window-weighted mean square.
    """
    samples = _real(samples, "samples")
    n = samples.shape[-1]
    factors = folding_factors(n)
    _rate(fs)
    if window is None:
        window = np.ones(n)
    window = _real(window, "window")
    if window.shape != (n,) or not np.any(window):
        raise ValueError("window must have n weights and positive energy")
    raw = np.fft.rfft(samples * window)
    return factors * np.abs(raw)**2 / (fs * np.dot(window, window))


def coloured_noise(psd, n, fs, rng, *, count=1):
    """Draw (count,n) real strain samples with a prescribed folded PSD.

    Exact zero-mean circulant Gaussian model. Spectral zeroes remove modes.
    Pass a seeded numpy.random.Generator. E[periodogram(x)] = psd.
    """
    psd, factors = _spectrum(psd, n, fs)
    if isinstance(count, bool) or not isinstance(count, numbers.Integral) or count < 1:
        raise ValueError("count must be a positive integer")
    # rFFT of iid N(0,1) already has the required conjugacy and endpoint laws.
    white = rng.standard_normal((count, n))
    return np.fft.irfft(np.fft.rfft(white) * np.sqrt(fs * psd / factors), n=n)


def whiten(samples, psd, fs):
    """Whiten (...,n) real strain using the known positive folded PSD.

    Output is dimensionless, same shape, with identity population covariance
    under the circulant model. A masked subspace requires separate projection.
    """
    samples = _real(samples, "samples")
    n = samples.shape[-1]
    psd, factors = _spectrum(psd, n, fs)
    if np.any(psd == 0):
        raise ValueError("whitening requires a strictly positive PSD in all bins")
    return np.fft.irfft(np.fft.rfft(samples) * np.sqrt(factors / (fs * psd)), n=n)
