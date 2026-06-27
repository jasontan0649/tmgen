"""
Unit tests for the random traffic matrix generator.
"""

import unittest

import numpy as np

from tmgen.random import generate_random
from tmgen.exceptions import (
    InvalidNodeCountError,
    InvalidParameterError,
)


class TestRandomGenerator(unittest.TestCase):

    def test_matrix_shape(self):
        matrix = generate_random(nodes=10)

        self.assertEqual(matrix.shape, (10, 10))

    def test_zero_diagonal(self):
        matrix = generate_random(nodes=8)

        np.testing.assert_array_equal(
            np.diag(matrix),
            np.zeros(8),
        )

    def test_min_max_range(self):
        matrix = generate_random(
            nodes=10,
            min_demand=10,
            max_demand=20,
        )

        non_zero = matrix[matrix > 0]

        self.assertTrue(np.all(non_zero >= 10))
        self.assertTrue(np.all(non_zero <= 20))

    def test_reproducibility(self):
        matrix1 = generate_random(
            nodes=10,
            seed=42,
        )

        matrix2 = generate_random(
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
            generate_random(nodes=1)

    def test_negative_min_demand(self):
        with self.assertRaises(
            InvalidParameterError
        ):
            generate_random(
                nodes=10,
                min_demand=-1,
            )

    def test_invalid_max_demand(self):
        with self.assertRaises(
            InvalidParameterError
        ):
            generate_random(
                nodes=10,
                min_demand=10,
                max_demand=5,
            )

    def test_equal_min_max_demand(self):
        with self.assertRaises(
            InvalidParameterError
        ):
            generate_random(
                nodes=10,
                min_demand=10,
                max_demand=10,
            )


if __name__ == "__main__":
    unittest.main()