"""Fractal construction utilities."""

from __future__ import annotations

import math

import numpy as np
from numpy.typing import NDArray


def mandelbrot_escape(
    width: int,
    height: int,
    *,
    xlim: tuple[float, float] = (-2.0, 1.0),
    ylim: tuple[float, float] = (-1.5, 1.5),
    max_iter: int = 100,
) -> NDArray[np.integer]:
    """Return escape iteration counts for the Mandelbrot set."""
    if width <= 0 or height <= 0:
        raise ValueError("width and height must be positive")
    if max_iter <= 0:
        raise ValueError("max_iter must be positive")

    x = np.linspace(xlim[0], xlim[1], width)
    y = np.linspace(ylim[0], ylim[1], height)
    c = x[None, :] + 1j * y[:, None]
    z = np.zeros_like(c)
    escaped_at = np.full(c.shape, max_iter, dtype=np.int32)
    active = np.ones(c.shape, dtype=bool)

    for iteration in range(max_iter):
        z[active] = z[active] * z[active] + c[active]
        escaped = active & (np.abs(z) > 2.0)
        escaped_at[escaped] = iteration
        active &= ~escaped
        if not active.any():
            break

    return escaped_at


def koch_curve(
    iterations: int,
    *,
    start: tuple[float, float] = (0.0, 0.0),
    end: tuple[float, float] = (1.0, 0.0),
) -> NDArray[np.floating]:
    """Return vertices of the Koch curve after ``iterations`` refinements."""
    if iterations < 0:
        raise ValueError("iterations must be non-negative")

    vertices = np.array([start, end], dtype=float)
    angle = math.pi / 3.0
    rotation = np.array(
        [
            [math.cos(angle), -math.sin(angle)],
            [math.sin(angle), math.cos(angle)],
        ],
        dtype=float,
    )

    for _ in range(iterations):
        refined: list[NDArray[np.floating]] = []
        for p0, p4 in zip(vertices[:-1], vertices[1:], strict=True):
            segment = p4 - p0
            p1 = p0 + segment / 3.0
            p3 = p0 + 2.0 * segment / 3.0
            p2 = p1 + rotation @ (p3 - p1)
            refined.extend([p0, p1, p2, p3])
        refined.append(vertices[-1])
        vertices = np.vstack(refined)

    return vertices
