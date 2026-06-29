"""Fixed-step integrators used across the course notebooks."""

from __future__ import annotations

from collections.abc import Callable

import numpy as np
from numpy.typing import ArrayLike, NDArray

State = NDArray[np.floating]
RHS = Callable[[float, State], ArrayLike]


def _as_state(value: ArrayLike) -> State:
    return np.asarray(value, dtype=float)


def _evaluate(rhs: RHS, t: float, y: State) -> State:
    return _as_state(rhs(t, y))


def euler_step(rhs: RHS, t: float, y: ArrayLike, dt: float) -> State:
    """Advance one explicit Euler step."""
    state = _as_state(y)
    return state + dt * _evaluate(rhs, t, state)


def heun_step(rhs: RHS, t: float, y: ArrayLike, dt: float) -> State:
    """Advance one improved Euler/Heun step."""
    state = _as_state(y)
    k1 = _evaluate(rhs, t, state)
    predictor = state + dt * k1
    k2 = _evaluate(rhs, t + dt, predictor)
    return state + 0.5 * dt * (k1 + k2)


def rk4_step(rhs: RHS, t: float, y: ArrayLike, dt: float) -> State:
    """Advance one classical fourth-order Runge-Kutta step."""
    state = _as_state(y)
    k1 = _evaluate(rhs, t, state)
    k2 = _evaluate(rhs, t + 0.5 * dt, state + 0.5 * dt * k1)
    k3 = _evaluate(rhs, t + 0.5 * dt, state + 0.5 * dt * k2)
    k4 = _evaluate(rhs, t + dt, state + dt * k3)
    return state + (dt / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)


_METHODS: dict[str, Callable[[RHS, float, ArrayLike, float], State]] = {
    "euler": euler_step,
    "heun": heun_step,
    "rk4": rk4_step,
}


def integrate_ode(
    rhs: RHS,
    y0: ArrayLike,
    t: ArrayLike,
    *,
    method: str = "rk4",
) -> State:
    """Integrate an ODE over an explicit time grid.

    Parameters
    ----------
    rhs:
        Function with signature ``rhs(t, y)``.
    y0:
        Initial state. Scalars and vectors are supported.
    t:
        Monotonic one-dimensional time grid.
    method:
        One of ``"euler"``, ``"heun"`` or ``"rk4"``.
    """
    time = np.asarray(t, dtype=float)
    if time.ndim != 1 or time.size < 2:
        raise ValueError("t must be a one-dimensional grid with at least two points")
    if np.any(np.diff(time) <= 0.0):
        raise ValueError("t must be strictly increasing")
    if method not in _METHODS:
        available = ", ".join(sorted(_METHODS))
        raise ValueError(f"unknown method {method!r}; available methods: {available}")

    state = _as_state(y0)
    trajectory = np.empty((time.size,) + state.shape, dtype=float)
    trajectory[0] = state
    stepper = _METHODS[method]

    for index, (t0, t1) in enumerate(zip(time[:-1], time[1:], strict=True), start=1):
        state = stepper(rhs, float(t0), state, float(t1 - t0))
        trajectory[index] = state

    return trajectory
