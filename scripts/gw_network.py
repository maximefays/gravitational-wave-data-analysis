"""One fixed-frequency, fixed-sky network model. See NET-PROJ-001 and NET-NULL-001.

The detector axis is first, with optional independent data vectors in columns.
C is the covariance of the *input coefficients*, in squared coefficient units,
including FFT/PSD normalization already. C = E[n nᴴ]; proper complex Gaussian
noise has E[n nᵀ]=0. Use the same basis (including site delays) for F, C, d.
The geometric projection works for real data too; its null law then changes.
"""
from dataclasses import dataclass

import numpy as np


def _finite(array, name):
    array = np.asarray(array, dtype=np.complex128)
    if not np.all(np.isfinite(array)):
        raise ValueError(f"{name} must be finite")
    return array


@dataclass
class NetworkModel:
    """Cholesky and SVD factors; construct using factor_network."""
    cholesky: np.ndarray
    left: np.ndarray
    singular_values: np.ndarray
    right_h: np.ndarray
    rank: int
    independent_sites: bool

    def whiten(self, data):
        """Map (D,) or (D,B) data to dimensionless coefficients of unit covariance."""
        data = _finite(data, "data")
        if data.ndim not in (1, 2) or data.shape[0] != self.left.shape[0]:
            raise ValueError("data must have shape (D,) or (D,B)")
        return np.linalg.solve(self.cholesky, data)

    def evaluate(self, data):
        """Return (signal energy, null energy), scalar or (B,), in whitened units.

        For proper complex noise and exactly specified retained signal span, twice
        the first statistic is the fixed-hypothesis 2 log generalized likelihood
        ratio. Twice the second is a residual consistency statistic. No search
        trials correction is applied. Compute powers directly in each basis.
        """
        components = self.left.conj().T @ self.whiten(data)
        power = np.abs(components) ** 2
        return power[:self.rank].sum(axis=0), power[self.rank:].sum(axis=0)

    def incoherent_null_energy(self, data):
        """Diagonal contribution to null energy in independently whitened sites.

        Removes all intersite cross products. A dense whitener mixes physical
        sites, so its diagonal energy has a different interpretation.
        """
        if not self.independent_sites:
            raise ValueError("detector-diagonal covariance required for this veto")
        null_basis = self.left[:, self.rank:]
        site_weights = np.sum(np.abs(null_basis)**2, axis=1)
        return site_weights @ np.abs(self.whiten(data))**2

    def reconstruct(self, data, ridge=0.0):
        """Return minimum-norm polarization coefficients (p,) or (p,B).

        Operates on retained modes only. ridge >= 0 has units of a singular
        value of the whitened response. Its square multiplies ||h||² in the
        penalized objective. Polarizations must have commensurate units.
        """
        if not np.isscalar(ridge) or not np.isreal(ridge) or not np.isfinite(ridge) or ridge < 0:
            raise ValueError("ridge must be a finite nonnegative real scalar")
        singular = self.singular_values[:self.rank]
        weights = 1.0 / singular if ridge == 0 else (singular / np.hypot(singular, ridge)) / np.hypot(singular, ridge)
        coords = self.left[:, :self.rank].conj().T @ self.whiten(data)
        if coords.ndim == 2:
            weights = weights[:, None]
        return self.right_h[:self.rank].conj().T @ (weights * coords)


def factor_network(response, covariance, rcond=None):
    """Factor F (D,p) and Hermitian positive-definite C (D,D) once per hypothesis.

    With L Lᴴ=C, SVD(L⁻¹F)=U diag(s) Vᴴ. A mode is kept if s>rcond*s_max.
    Default rcond = machine epsilon * max(D,p) approximates numerical rank.
    A larger tolerance explicitly changes the fitted signal space. The input
    convention is d=Fh+n; response maps polarization to data coefficient units.
    Full left basis storage is O(D²), appropriate for small detector networks.
    """
    response = _finite(response, "response")
    covariance = _finite(covariance, "covariance")
    if response.ndim != 2 or min(response.shape) < 1:
        raise ValueError("response must be a nonempty (D,p) matrix")
    detectors = response.shape[0]
    if covariance.shape != (detectors, detectors):
        raise ValueError("covariance must have shape (D,D)")
    scale = np.max(np.abs(covariance))
    if np.max(np.abs(covariance - covariance.conj().T)) > 1e-12 * scale:
        raise ValueError("covariance must be Hermitian")
    try:
        cholesky = np.linalg.cholesky((covariance + covariance.conj().T) / 2)
    except np.linalg.LinAlgError as error:
        raise ValueError("covariance must be positive definite") from error
    if rcond is None:
        rcond = np.finfo(float).eps * max(response.shape)
    if not np.isscalar(rcond) or not np.isreal(rcond) or not np.isfinite(rcond) or rcond < 0:
        raise ValueError("rcond must be a finite nonnegative real scalar")
    whitened = np.linalg.solve(cholesky, response)
    left, singular, right_h = np.linalg.svd(whitened, full_matrices=True)
    rank = int(np.sum(singular > rcond * singular[0]))
    diagonal = np.array_equal(covariance, np.diag(np.diag(covariance)))
    return NetworkModel(cholesky, left, singular, right_h, rank, diagonal)


def complex_noise(cholesky, count, rng):
    """Simulate (D,count) proper Gaussian coefficients, using a factor L of C.

    The output has covariance L Lᴴ. A generic square root is also accepted.
    Pass a seeded numpy.random.Generator for reproducibility.
    """
    factor = _finite(cholesky, "cholesky")
    if factor.ndim != 2 or min(factor.shape) < 1 or not isinstance(count, (int, np.integer)) or count < 1:
        raise ValueError("a nonempty matrix and a positive integer count are required")
    shape = (factor.shape[1], count)
    return factor @ ((rng.standard_normal(shape) + 1j * rng.standard_normal(shape)) / np.sqrt(2))


if __name__ == "__main__":
    # Two independent tensor responses span all measurements; a one-site impulse fits.
    model = factor_network([[1, 1], [1, -1]], np.eye(2))
    print("rank, projected energy, null energy:", model.rank, *model.evaluate([1, 0]))
