import numpy as np

from simcompy.fractals import koch_curve, mandelbrot_escape


def test_koch_curve_vertex_count() -> None:
    assert koch_curve(0).shape == (2, 2)
    assert koch_curve(2).shape == (17, 2)


def test_koch_curve_first_peak() -> None:
    curve = koch_curve(1)

    assert np.isclose(curve[2, 1], np.sqrt(3.0) / 6.0)


def test_mandelbrot_center_does_not_escape() -> None:
    counts = mandelbrot_escape(3, 3, xlim=(-1.0, 1.0), ylim=(-1.0, 1.0), max_iter=20)

    assert counts[1, 1] == 20
