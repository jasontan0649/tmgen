"""
Utility functions for TMGen.

This module provides reusable helper functions shared across the TMGen
package, including validation, normalization, and random number generation.
"""

from __future__ import annotations

from typing import Optional

import numpy as np

from .exceptions import (
    InvalidMatrixError,
    InvalidNodeCountError,
)


def validate_node_count(nodes: int) -> None:
    """
    Validate the number of network nodes.

    Parameters
    ----------
    nodes : int
        Number of nodes.

    Raises
    ------
    InvalidNodeCountError
        If the node count is less than 2.
    """

    if not isinstance(nodes, int):
        raise TypeError("'nodes' must be an integer.")

    if nodes < 2:
        raise InvalidNodeCountError(nodes)


def create_rng(seed: Optional[int] = None) -> np.random.Generator:
    """
    Create a NumPy random number generator.

    Parameters
    ----------
    seed : int, optional
        Random seed.

    Returns
    -------
    numpy.random.Generator
    """

    return np.random.default_rng(seed)


def zero_diagonal(matrix: np.ndarray) -> np.ndarray:
    """
    Set all diagonal elements to zero.

    Traffic from a node to itself is assumed to be zero.

    Parameters
    ----------
    matrix : numpy.ndarray

    Returns
    -------
    numpy.ndarray
    """

    matrix = matrix.copy()
    np.fill_diagonal(matrix, 0.0)
    return matrix


def validate_matrix(matrix: np.ndarray) -> None:
    """
    Validate a traffic matrix.

    Parameters
    ----------
    matrix : numpy.ndarray

    Raises
    ------
    InvalidMatrixError
    """

    if not isinstance(matrix, np.ndarray):
        raise InvalidMatrixError(
            "Traffic matrix must be a NumPy array."
        )

    if matrix.ndim != 2:
        raise InvalidMatrixError(
            "Traffic matrix must be two-dimensional."
        )

    rows, cols = matrix.shape

    if rows != cols:
        raise InvalidMatrixError(
            "Traffic matrix must be square."
        )

    if np.any(matrix < 0):
        raise InvalidMatrixError(
            "Traffic matrix cannot contain negative values."
        )


def normalize_matrix(
    matrix: np.ndarray,
    target_sum: float = 1.0,
) -> np.ndarray:
    """
    Normalize a traffic matrix so that all entries sum to target_sum.

    Parameters
    ----------
    matrix : numpy.ndarray

    target_sum : float

    Returns
    -------
    numpy.ndarray
    """

    validate_matrix(matrix)

    total = matrix.sum()

    if total == 0:
        return matrix.copy()

    return matrix * (target_sum / total)


def matrix_statistics(matrix: np.ndarray) -> dict:
    """
    Compute basic statistics for a traffic matrix.

    Parameters
    ----------
    matrix : numpy.ndarray

    Returns
    -------
    dict
    """

    validate_matrix(matrix)

    return {
        "shape": matrix.shape,
        "sum": float(matrix.sum()),
        "mean": float(matrix.mean()),
        "std": float(matrix.std()),
        "min": float(matrix.min()),
        "max": float(matrix.max()),
    }