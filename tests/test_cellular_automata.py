import numpy as np

from simcompy.cellular_automata import evolve_elementary_ca, game_of_life_step


def test_rule_30_first_generation_from_single_seed() -> None:
    initial = np.zeros(7, dtype=np.uint8)
    initial[3] = 1

    history = evolve_elementary_ca(initial, rule=30, steps=1, boundary="constant")

    assert history.shape == (2, 7)
    assert np.array_equal(history[1], [0, 0, 1, 1, 1, 0, 0])


def test_game_of_life_blinker_rotates() -> None:
    grid = np.zeros((5, 5), dtype=bool)
    grid[2, 1:4] = True
    expected = np.zeros((5, 5), dtype=bool)
    expected[1:4, 2] = True

    assert np.array_equal(game_of_life_step(grid, boundary="constant"), expected)
