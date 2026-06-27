"""
Gravity traffic matrix generator.

This module implements the classical gravity traffic model, where the
traffic demand between two nodes is proportional to the product of
their origin and destination weights.

Theory
------
The gravity model assumes that the traffic demand between an origin
node i and a destination node j is proportional to

    T(i, j) ∝ O(i) × D(j)

where

- O(i) is the origin (source) weight.
- D(j) is the destination (sink) weight.

The resulting traffic matrix is normalized to the specified total
traffic demand, and self-traffic (diagonal elements) is set to zero.

Notes
-----
This implementation provides a generic gravity-based traffic matrix
generator intended for simulation and networking research.
"""

from __future__ import annotations

import numpy as np

from .exceptions import InvalidParameterError
from .utils import (
    create_rng,
    validate_node_count,
    validate_matrix,
    zero_diagonal,
)


def generate_gravity(
    nodes: int,
    total_demand: float = 1.0,
    seed: int | None = None,
) -> np.ndarray:
    """
    Generate a traffic matrix using the gravity model.

    Parameters
    ----------
    nodes : int
        Number of network nodes.

    total_demand : float, default=1.0
        Desired total traffic demand after normalization.

    seed : int, optional
        Random seed for reproducibility.

    Returns
    -------
    numpy.ndarray
        A square traffic matrix with zero self-traffic.
    """

    validate_node_count(nodes)

    if total_demand <= 0:
        raise InvalidParameterError(
            "total_demand",
            total_demand,
        )

    rng = create_rng(seed)

    # Generate origin and destination weights.
    origin = rng.random(nodes)
    destination = rng.random(nodes)

    # Normalize the weights.
    origin /= origin.sum()
    destination /= destination.sum()

    # Compute the gravity traffic matrix.
    matrix = np.outer(origin, destination)

    # Remove self-traffic.
    matrix = zero_diagonal(matrix)

    # Normalize to the specified total demand.
    matrix *= total_demand / matrix.sum()

    validate_matrix(matrix)

    return matrix