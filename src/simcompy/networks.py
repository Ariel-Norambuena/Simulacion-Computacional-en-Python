"""Network models and metrics."""

from __future__ import annotations

from collections import deque

import numpy as np
from numpy.typing import ArrayLike, NDArray


def erdos_renyi_adjacency(
    n_nodes: int,
    probability: float,
    *,
    directed: bool = False,
    self_loops: bool = False,
    seed: int | None = None,
) -> NDArray[np.integer]:
    """Generate an Erdos-Renyi adjacency matrix."""
    if n_nodes <= 0:
        raise ValueError("n_nodes must be positive")
    if not 0.0 <= probability <= 1.0:
        raise ValueError("probability must be between 0 and 1")

    rng = np.random.default_rng(seed)
    random_matrix = rng.random((n_nodes, n_nodes))

    if directed:
        adjacency = random_matrix < probability
    else:
        upper = np.triu(random_matrix < probability, k=1)
        adjacency = upper | upper.T

    if self_loops:
        np.fill_diagonal(adjacency, random_matrix.diagonal() < probability)
    else:
        np.fill_diagonal(adjacency, False)

    return adjacency.astype(np.uint8)


def degree_sequence(adjacency: ArrayLike) -> NDArray[np.integer]:
    """Return node degrees from an adjacency matrix."""
    matrix = np.asarray(adjacency)
    if matrix.ndim != 2 or matrix.shape[0] != matrix.shape[1]:
        raise ValueError("adjacency must be a square matrix")
    return matrix.sum(axis=1).astype(int)


def connected_component_sizes(adjacency: ArrayLike) -> list[int]:
    """Return connected component sizes for an undirected adjacency matrix."""
    matrix = np.asarray(adjacency, dtype=bool)
    if matrix.ndim != 2 or matrix.shape[0] != matrix.shape[1]:
        raise ValueError("adjacency must be a square matrix")

    n_nodes = matrix.shape[0]
    visited = np.zeros(n_nodes, dtype=bool)
    sizes: list[int] = []

    for start in range(n_nodes):
        if visited[start]:
            continue
        queue: deque[int] = deque([start])
        visited[start] = True
        size = 0
        while queue:
            node = queue.popleft()
            size += 1
            for neighbor in np.flatnonzero(matrix[node]):
                if not visited[neighbor]:
                    visited[neighbor] = True
                    queue.append(int(neighbor))
        sizes.append(size)

    return sorted(sizes, reverse=True)


def giant_component_size(adjacency: ArrayLike) -> int:
    """Return the size of the largest connected component."""
    return connected_component_sizes(adjacency)[0]
