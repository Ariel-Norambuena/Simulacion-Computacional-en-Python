import numpy as np

from simcompy.dynamical_systems import (
    kuramoto_order_parameter,
    logistic_map,
    lorenz_rhs,
    sir_rhs,
)


def test_lorenz_rhs_at_reference_state() -> None:
    rhs = lorenz_rhs(0.0, [1.0, 1.0, 1.0])

    assert np.allclose(rhs, [0.0, 26.0, -5.0 / 3.0])


def test_sir_rhs_conserves_population() -> None:
    rhs = sir_rhs(0.0, [0.9, 0.1, 0.0], beta=0.3, gamma=0.1)

    assert np.isclose(rhs.sum(), 0.0)


def test_logistic_map_known_values() -> None:
    values = logistic_map(0.25, 2.0, 2)

    assert np.allclose(values, [0.25, 0.375, 0.46875])


def test_kuramoto_order_parameter_synchronized() -> None:
    order = kuramoto_order_parameter([0.0, 0.0, 0.0])

    assert np.isclose(abs(order), 1.0)
