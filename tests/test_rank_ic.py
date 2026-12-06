import math
import unittest

from src.rank_ic import rank_ic


class RankIcTests(unittest.TestCase):
    def test_perfect_positive_relationship(self) -> None:
        self.assertAlmostEqual(rank_ic([1, 2, 3], [10, 20, 30]), 1.0)

    def test_perfect_negative_relationship(self) -> None:
        self.assertAlmostEqual(rank_ic([1, 2, 3], [30, 20, 10]), -1.0)

    def test_missing_pairs_are_ignored(self) -> None:
        self.assertAlmostEqual(
            rank_ic([1, None, 3, math.nan], [10, 20, 30, 40]),
            1.0,
        )

    def test_tied_values_use_average_ranks(self) -> None:
        self.assertAlmostEqual(
            rank_ic([1, 1, 2], [1, 2, 3]),
            0.8660254037844386,
        )

    def test_constant_series_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            rank_ic([1, 1, 1], [1, 2, 3])


if __name__ == "__main__":
    unittest.main()
