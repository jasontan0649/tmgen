"""
Random traffic matrix generator.

This module implements a uniform random traffic model where each
source-destination pair is assigned an independent traffic demand.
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


def generate_random(
    nodes: int,
    min_demand: float = 0.0,
    max_demand: float = 1.0,
    seed: int | None = None,
) -> np.ndarray:
    """
    Generate a uniformly distributed random traffic matrix.

    Parameters
    ----------
    nodes : int
        Number of network nodes.

    min_demand : float, default=0.0
        Minimum traffic demand.

    max_demand : float, default=1.0
        Maximum traffic demand.

    seed : int, optional
        Random seed for reproducibility.

    Returns
    -------
    numpy.ndarray
        Square traffic matrix with zero diagonal.
    """

    validate_node_count(nodes)

    if min_demand < 0:
        raise InvalidParameterError("min_demand", min_demand)

    if max_demand <= min_demand:
        raise InvalidParameterError("max_demand", max_demand)

    rng = create_rng(seed)

    matrix = rng.uniform(
        low=min_demand,
        high=max_demand,
        size=(nodes, nodes),
    )

    matrix = zero_diagonal(matrix)

    validate_matrix(matrix)

    return matrix