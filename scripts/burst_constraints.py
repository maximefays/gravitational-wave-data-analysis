"""One real whitened response sample in the SNR-variability model of Mohanty et al."""
import numpy as np


def variability_fit(data, response, derivatives, penalty):
    """Fit one unrestricted amplitude along a direction with an angular penalty.

    The response has two independent real polarization columns. Each derivative
    is in the same detector, polarization, and angular coordinate convention.
    Return the fitted detector signal, its log likelihood gain and that gain
    minus the direction penalty. At an exactly degenerate optimum different
    maximizing directions can give different unpenalized scores.
    """
    if any(np.iscomplexobj(x) for x in (data, response, derivatives)):
        raise ValueError("the response, derivatives and data must be real")
    data = np.asarray(data, dtype=float)
    response = np.asarray(response, dtype=float)
    derivatives = np.asarray(derivatives, dtype=float)
    if response.ndim != 2 or response.shape[1] != 2 or data.shape != (len(response),):
        raise ValueError("expected a detector vector and a two-column response")
    if derivatives.shape != (2, *response.shape):
        raise ValueError("supply both angular derivatives of the response")
    if not all(np.isfinite(x).all() for x in (data, response, derivatives, penalty)) or penalty < 0:
        raise ValueError("inputs must be finite and the penalty nonnegative")
    u, s, vh = np.linalg.svd(response, full_matrices=False)
    if len(s) != 2 or s[1] <= np.finfo(float).eps * max(response.shape) * s[0]:
        raise ValueError("the variability model requires a resolved two-dimensional response")
    # Columns map an orthonormal response-plane direction back to polarizations.
    gradients = derivatives @ (vh.T / s)
    metric = sum(gradient.T @ gradient for gradient in gradients)
    y = u.T @ data
    effective = np.outer(y, y) / 2 - penalty * metric
    eigenvalues, directions = np.linalg.eigh(effective)
    direction = directions[:, -1]
    amplitude = direction @ y
    return (u @ direction) * amplitude, amplitude**2 / 2, eigenvalues[-1]
