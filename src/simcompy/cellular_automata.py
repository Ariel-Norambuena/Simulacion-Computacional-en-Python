"""Cellular automata helpers."""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike, NDArray


def wolfram_lookup(rule: int) -> NDArray[np.integer]:
    """Return the eight output bits of an elementary Wolfram rule."""
    if not 0 <= rule <= 255:
        raise ValueError("rule must be between 0 and 255")
    return ((rule >> np.arange(8)) & 1).astype(np.uint8)


def elementary_ca_step(
    state: ArrayLike,
    rule: int,
    *,
    boundary: str = "periodic",
) -> NDArray[np.integer]:
    """Advance one step of a one-dimensional elementary cellular automaton."""
    cells = np.asarray(state, dtype=np.uint8)
    if cells.ndim != 1:
        raise ValueError("state must be one-dimensional")
    if boundary == "periodic":
        left = np.roll(cells, 1)
        right = np.roll(cells, -1)
    elif boundary == "constant":
        padded = np.pad(cells, 1, mode="constant")
        left = padded[:-2]
        right = padded[2:]
    else:
        raise ValueError("boundary must be 'periodic' or 'constant'")

    neighborhood = 4 * left + 2 * cells + right
    return wolfram_lookup(rule)[neighborhood]


def evolve_elementary_ca(
    initial_state: ArrayLike,
    rule: int,
    steps: int,
    *,
    boundary: str = "periodic",
) -> NDArray[np.integer]:
    """Return the full space-time history of an elementary cellular automaton."""
    if steps < 0:
        raise ValueError("steps must be non-negative")
    state = np.asarray(initial_state, dtype=np.uint8)
    history = np.empty((steps + 1, state.size), dtype=np.uint8)
    history[0] = state
    for index in range(steps):
        history[index + 1] = elementary_ca_step(history[index], rule, boundary=boundary)
    return history


def game_of_life_step(
    grid: ArrayLike,
    *,
    boundary: str = "wrap",
) -> NDArray[np.bool_]:
    """Advance one Conway Game of Life step."""
    cells = np.asarray(grid, dtype=bool)
    if cells.ndim != 2:
        raise ValueError("grid must be two-dimensional")
    alive = cells.astype(np.uint8)

    if boundary == "wrap":
        neighbors = sum(
            np.roll(np.roll(alive, row_shift, axis=0), col_shift, axis=1)
            for row_shift in (-1, 0, 1)
            for col_shift in (-1, 0, 1)
            if (row_shift, col_shift) != (0, 0)
        )
    elif boundary == "constant":
        padded = np.pad(alive, 1, mode="constant")
        neighbors = sum(
            padded[
                1 + row_shift : 1 + row_shift + cells.shape[0],
                1 + col_shift : 1 + col_shift + cells.shape[1],
            ]
            for row_shift in (-1, 0, 1)
            for col_shift in (-1, 0, 1)
            if (row_shift, col_shift) != (0, 0)
        )
    else:
        raise ValueError("boundary must be 'wrap' or 'constant'")

    return (cells & ((neighbors == 2) | (neighbors == 3))) | (~cells & (neighbors == 3))
