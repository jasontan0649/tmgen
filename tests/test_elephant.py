"""
Unit tests for the elephant flow traffic matrix generator.
"""

import unittest

import numpy as np

from tmgen.elephant import generate_elephant
from tmgen.exceptions import (
    InvalidNodeCountError,
    InvalidParameterError,
)


class TestElephantGenerator(unittest.TestCase):

    def test_matrix_shape(self):
        matrix = generate_elephant(nodes=10)

        self.assertEqual(matrix.shape, (10, 10))

    def test_zero_diagonal(self):
        matrix = generate_elephant(nodes=8)

        np.testing.assert_array_equal(
            np.diag(matrix),
            np.zeros(8),
        )

    def test_total_demand(self):
        total = 500.0

        matrix = generate_elephant(
            nodes=10,
            total_demand=total,
        )

        self.assertAlmostEqual(
            matrix.sum(),
            total,
            places=6,
        )

    def test_reproducibility(self):
        matrix1 = generate_elephant(
            nodes=10,
            seed=42,
        )

        matrix2 = generate_elephant(
            nodes=10,
            seed=42,
        )

        np.testing.assert_array_equal(
            matrix1,
            matrix2,
        )

    def test_invalid_node_count(self):
        with self.assertRaises(
            InvalidNodeCountError
        ):
            generate_elephant(nodes=1)

    def test_invalid_elephant_ratio_zero(self):
        with self.assertRaises(
            InvalidParameterError
        ):
            generate_elephant(
                nodes=10,
                elephant_ratio=0,
            )

    def test_invalid_elephant_ratio_large(self):
        with self.assertRaises(
            InvalidParameterError
        ):
            generate_elephant(
                nodes=10,
                elephant_ratio=1.5,
            )

    def test_invalid_elephant_factor(self):
        with self.assertRaises(
            InvalidParameterError
        ):
            generate_elephant(
                nodes=10,
                elephant_factor=1,
            )

    def test_invalid_total_demand(self):
        with self.assertRaises(
            InvalidParameterError
        ):
            generate_elephant(
                nodes=10,
                total_demand=0,
            )


if __name__ == "__main__":
    unittest.main()