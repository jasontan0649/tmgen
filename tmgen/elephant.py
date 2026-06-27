"""
Elephant flow traffic matrix generator.

This module implements an elephant-flow traffic model, where a small
fraction of source-destination pairs carry significantly larger traffic
demands than the remaining flows.

Notes
-----
This model is intended to simulate traffic matrices dominated by a
small number of high-volume ("elephant") flows alongside many
low-volume ("mice") flows. It is commonly used for benchmarking
traffic engineering, routing, and Software-Defined Networking (SDN)
algorithms.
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


def generate_elephant(
    nodes: int,
    elephant_ratio: float = 0.1,
    elephant_factor: float = 10.0,
    total_demand: float = 1.0,
    seed: int | None = None,
) -> np.ndarray:
    """
    Generate a traffic matrix with elephant flows.

    Parameters
    ----------
    nodes : int
        Number of network nodes.

    elephant_ratio : float, default=0.1
        Fraction of flows designated as elephant flows.

    elephant_factor : float, default=10.0
        Multiplicative factor applied to elephant flows.

    total_demand : float, default=1.0
        Desired total traffic demand after normalization.

    seed : int, optional
        Random seed for reproducibility.

    Returns
    -------
    numpy.ndarray
        Square traffic matrix with zero self-traffic.
    """

    validate_node_count(nodes)

    if not (0 < elephant_ratio < 1):
        raise InvalidParameterError(
            "elephant_ratio",
            elephant_ratio,
        )

    if elephant_factor <= 1:
        raise InvalidParameterError(
            "elephant_factor",
            elephant_factor,
        )

    if total_demand <= 0:
        raise InvalidParameterError(
            "total_demand",
            total_demand,
        )

    rng = create_rng(seed)

    # Generate a baseline traffic matrix.
    matrix = rng.random((nodes, nodes))

    matrix = zero_diagonal(matrix)

    # Number of elephant flows.
    num_flows = nodes * (nodes - 1)
    num_elephants = max(
        1,
        int(elephant_ratio * num_flows),
    )

    # Select elephant flows.
    valid_indices = np.argwhere(~np.eye(nodes, dtype=bool))

    selected = rng.choice(
        len(valid_indices),
        size=num_elephants,
        replace=False,
    )

    for idx in selected:
        i, j = valid_indices[idx]
        matrix[i, j] *= elephant_factor

    # Normalize to the requested total demand.
    matrix *= total_demand / matrix.sum()

    validate_matrix(matrix)

    return matrix