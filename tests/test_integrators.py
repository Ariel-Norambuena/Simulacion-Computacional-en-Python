import numpy as np

from simcompy.integrators import heun_step, integrate_ode, rk4_step


def test_rk4_matches_exponential_decay() -> None:
    time = np.linspace(0.0, 1.0, 11)
    trajectory = integrate_ode(lambda _t, y: -y, 1.0, time, method="rk4")

    assert np.isclose(trajectory[-1], np.exp(-1.0), rtol=1e-5)


def test_heun_step_for_linear_growth() -> None:
    result = heun_step(lambda _t, y: y, 0.0, np.array([1.0]), 0.1)

    assert np.allclose(result, [1.105])


def test_rk4_preserves_shape() -> None:
    result = rk4_step(lambda _t, y: np.array([y[1], -y[0]]), 0.0, np.array([1.0, 0.0]), 0.1)

    assert result.shape == (2,)
