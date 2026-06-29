"""Common dynamical systems used in the course."""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike, NDArray


def lorenz_rhs(
    _t: float,
    state: ArrayLike,
    *,
    sigma: float = 10.0,
    rho: float = 28.0,
    beta: float = 8.0 / 3.0,
) -> NDArray[np.floating]:
    """Right-hand side of the Lorenz system."""
    x, y, z = np.asarray(state, dtype=float)
    return np.array(
        [
            sigma * (y - x),
            x * (rho - z) - y,
            x * y - beta * z,
        ],
        dtype=float,
    )


def pendulum_rhs(
    _t: float,
    state: ArrayLike,
    *,
    damping: float = 0.0,
    gravity: float = 9.81,
    length: float = 1.0,
) -> NDArray[np.floating]:
    """Simple pendulum with optional linear damping."""
    theta, omega = np.asarray(state, dtype=float)
    return np.array(
        [
            omega,
            -damping * omega - (gravity / length) * np.sin(theta),
        ],
        dtype=float,
    )


def sir_rhs(
    _t: float,
    state: ArrayLike,
    *,
    beta: float,
    gamma: float,
    population: float = 1.0,
) -> NDArray[np.floating]:
    """Right-hand side of the SIR epidemiological model."""
    susceptible, infected, recovered = np.asarray(state, dtype=float)
    transmission = beta * susceptible * infected / population
    recovery = gamma * infected
    return np.array(
        [
            -transmission,
            transmission - recovery,
            recovery,
        ],
        dtype=float,
    )


def logistic_map(
    x0: float,
    r: float,
    n_steps: int,
    *,
    discard: int = 0,
) -> NDArray[np.floating]:
    """Iterate the logistic map ``x[n+1] = r*x[n]*(1-x[n])``."""
    if n_steps < 0:
        raise ValueError("n_steps must be non-negative")
    if discard < 0:
        raise ValueError("discard must be non-negative")

    values = np.empty(n_steps + 1, dtype=float)
    values[0] = x0
    for index in range(n_steps):
        values[index + 1] = r * values[index] * (1.0 - values[index])
    return values[discard:]


def kuramoto_order_parameter(phases: ArrayLike) -> complex:
    """Return the complex Kuramoto order parameter."""
    theta = np.asarray(phases, dtype=float)
    return complex(np.exp(1j * theta).mean())


def kuramoto_rhs(
    _t: float,
    phases: ArrayLike,
    *,
    natural_frequencies: ArrayLike,
    coupling: float,
) -> NDArray[np.floating]:
    """Mean-field Kuramoto model for all-to-all coupled oscillators."""
    theta = np.asarray(phases, dtype=float)
    omega = np.asarray(natural_frequencies, dtype=float)
    if theta.shape != omega.shape:
        raise ValueError("phases and natural_frequencies must have the same shape")
    phase_differences = theta[None, :] - theta[:, None]
    interaction = np.sin(phase_differences).sum(axis=1) / theta.size
    return omega + coupling * interaction
