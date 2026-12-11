"""Weighted sky-map operators for real quadratures of averaged cross spectra."""
import numpy as np


def map_operators(response, covariance, relative_cutoff):
    """Return dirty-map weights, Fisher matrix, clean-map weights and singular values.

    Rows are observed real quadratures and columns are real sky parameters.
    Covariance is the known positive-definite covariance of those quadratures.
    Keep singular values of the whitened response strictly above the relative
    cutoff times its largest singular value. The clean map is the minimum-norm
    solution in the retained space. Each weight matrix multiplies raw data.
    """
    if np.iscomplexobj(response) or np.iscomplexobj(covariance):
        raise ValueError("stack real and imaginary quadratures before fitting")
    response = np.asarray(response, dtype=float)
    covariance = np.asarray(covariance, dtype=float)
    if response.ndim != 2 or min(response.shape) < 1:
        raise ValueError("the response must be a nonempty matrix")
    if covariance.shape != (response.shape[0], response.shape[0]):
        raise ValueError("the covariance size must match the data dimension")
    if not np.all(np.isfinite(response)) or not np.all(np.isfinite(covariance)):
        raise ValueError("response and covariance must be finite")
    if not 0 <= relative_cutoff < 1:
        raise ValueError("relative_cutoff must lie in [0,1)")
    if np.max(np.abs(covariance - covariance.T)) > 1e-12 * np.max(np.abs(covariance)):
        raise ValueError("quadrature covariance must be symmetric")
    cholesky = np.linalg.cholesky(covariance)
    white = np.linalg.solve(cholesky, response)
    left, singular, right = np.linalg.svd(white, full_matrices=False)
    keep = singular > relative_cutoff * singular[0]
    inverse_white = (right[keep].T / singular[keep]) @ left[:, keep].T
    dirty = np.linalg.solve(cholesky.T, white).T
    clean = np.linalg.solve(cholesky.T, inverse_white.T).T
    return dirty, white.T @ white, clean, singular
