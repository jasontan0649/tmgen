"""
Unit tests for the log-normal traffic matrix generator.
"""

import unittest

import numpy as np

from tmgen.lognormal import generate_lognormal
from tmgen.exceptions import (
    InvalidNodeCountError,
    InvalidParameterError,
)


class TestLognormalGenerator(unittest.TestCase):

    def test_matrix_shape(self):
        matrix = generate_lognormal(nodes=10)

        self.assertEqual(matrix.shape, (10, 10))

    def test_zero_diagonal(self):
        matrix = generate_lognormal(nodes=8)

        np.testing.assert_array_equal(
            np.diag(matrix),
            np.zeros(8),
        )

    def test_positive_values(self):
        matrix = generate_lognormal(
            nodes=10,
            mean=0,
            sigma=1,
        )

        non_zero = matrix[matrix > 0]

        self.assertTrue(np.all(non_zero > 0))

    def test_reproducibility(self):
        matrix1 = generate_lognormal(
            nodes=10,
            seed=42,
        )

        matrix2 = generate_lognormal(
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
            generate_lognormal(nodes=1)

    def test_invalid_sigma(self):
        with self.assertRaises(
            InvalidParameterError
        ):
            generate_lognormal(
                nodes=10,
                sigma=0,
            )

    def test_negative_sigma(self):
        with self.assertRaises(
            InvalidParameterError
        ):
            generate_lognormal(
                nodes=10,
                sigma=-1,
            )

    def test_invalid_mean_type(self):
        with self.assertRaises(
            InvalidParameterError
        ):
            generate_lognormal(
                nodes=10,
                mean="invalid",
            )

    def test_invalid_sigma_type(self):
        with self.assertRaises(
            InvalidParameterError
        ):
            generate_lognormal(
                nodes=10,
                sigma="invalid",
            )


if __name__ == "__main__":
    unittest.main()