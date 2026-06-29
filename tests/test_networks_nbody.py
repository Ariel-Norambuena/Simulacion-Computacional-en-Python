import numpy as np

from simcompy.nbody import pairwise_accelerations
from simcompy.networks import degree_sequence, erdos_renyi_adjacency, giant_component_size


def test_erdos_renyi_undirected_is_symmetric() -> None:
    adjacency = erdos_renyi_adjacency(12, 0.4, seed=7)

    assert np.array_equal(adjacency, adjacency.T)
    assert np.all(np.diag(adjacency) == 0)


def test_degree_sequence_from_adjacency() -> None:
    adjacency = np.array([[0, 1, 1], [1, 0, 0], [1, 0, 0]])

    assert np.array_equal(degree_sequence(adjacency), [2, 1, 1])
    assert giant_component_size(adjacency) == 3


def test_pairwise_accelerations_two_equal_bodies() -> None:
    positions = np.array([[-1.0, 0.0], [1.0, 0.0]])
    masses = np.array([1.0, 1.0])

    accelerations = pairwise_accelerations(positions, masses)

    assert np.allclose(accelerations, [[0.25, 0.0], [-0.25, 0.0]])
