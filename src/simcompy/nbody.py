"""N-body mechanics helpers."""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike, NDArray


def pairwise_accelerations(
    positions: ArrayLike,
    masses: ArrayLike,
    *,
    gravitational_constant: float = 1.0,
    softening: float = 0.0,
) -> NDArray[np.floating]:
    """Compute gravitational accelerations for all bodies."""
    pos = np.asarray(positions, dtype=float)
    mass = np.asarray(masses, dtype=float)
    if pos.ndim != 2:
        raise ValueError("positions must have shape (n_bodies, n_dimensions)")
    if mass.ndim != 1 or mass.size != pos.shape[0]:
        raise ValueError("masses must have shape (n_bodies,)")
    if np.any(mass <= 0.0):
        raise ValueError("masses must be positive")

    displacement = pos[None, :, :] - pos[:, None, :]
    distance_squared = np.sum(displacement * displacement, axis=2) + softening**2
    np.fill_diagonal(distance_squared, np.inf)
    inverse_distance_cubed = distance_squared ** (-1.5)

    weighted = displacement * inverse_distance_cubed[:, :, None] * mass[None, :, None]
    return gravitational_constant * weighted.sum(axis=1)


def nbody_rhs(
    _t: float,
    state: ArrayLike,
    masses: ArrayLike,
    *,
    gravitational_constant: float = 1.0,
    dimensions: int = 2,
    softening: float = 0.0,
) -> NDArray[np.floating]:
    """First-order RHS for an N-body system.

    The state vector is ordered as ``positions.flatten(), velocities.flatten()``.
    """
    mass = np.asarray(masses, dtype=float)
    n_bodies = mass.size
    expected = 2 * n_bodies * dimensions
    flat_state = np.asarray(state, dtype=float).ravel()
    if flat_state.size != expected:
        raise ValueError(f"state must have {expected} elements")

    split = n_bodies * dimensions
    positions = flat_state[:split].reshape(n_bodies, dimensions)
    velocities = flat_state[split:].reshape(n_bodies, dimensions)
    accelerations = pairwise_accelerations(
        positions,
        mass,
        gravitational_constant=gravitational_constant,
        softening=softening,
    )
    return np.concatenate([velocities.ravel(), accelerations.ravel()])
