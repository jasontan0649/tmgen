"""
Hotspot traffic matrix generator.

This module implements a hotspot traffic model, where one network
node acts as a major traffic hotspot by generating or receiving a
disproportionately large amount of traffic.

Notes
-----
This model is useful for simulating data centers, CDN edge servers,
cloud services, or other highly connected network nodes that attract
or generate significantly more traffic than the rest of the network.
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


def generate_hotspot(
    nodes: int,
    hotspot_node: int | None = None,
    hotspot_factor: float = 5.0,
    total_demand: float = 1.0,
    bidirectional: bool = True,
    seed: int | None = None,
) -> np.ndarray:
    """
    Generate a hotspot traffic matrix.

    Parameters
    ----------
    nodes : int
        Number of network nodes.

    hotspot_node : int, optional
        Index of the hotspot node.
        If None, one is selected randomly.

    hotspot_factor : float, default=5.0
        Multiplier applied to hotspot traffic.

    total_demand : float, default=1.0
        Total traffic demand after normalization.

    bidirectional : bool, default=True
        If True, both incoming and outgoing traffic are amplified.
        Otherwise, only outgoing traffic is amplified.

    seed : int, optional
        Random seed.

    Returns
    -------
    numpy.ndarray
        Square traffic matrix with zero self-traffic.
    """

    validate_node_count(nodes)

    if hotspot_factor <= 1:
        raise InvalidParameterError(
            "hotspot_factor",
            hotspot_factor,
        )

    if total_demand <= 0:
        raise InvalidParameterError(
            "total_demand",
            total_demand,
        )

    rng = create_rng(seed)

    matrix = rng.random((nodes, nodes))

    if hotspot_node is None:
        hotspot_node = rng.integers(0, nodes)

    if hotspot_node < 0 or hotspot_node >= nodes:
        raise InvalidParameterError(
            "hotspot_node",
            hotspot_node,
        )

    # Increase outgoing traffic.
    matrix[hotspot_node, :] *= hotspot_factor

    # Optionally increase incoming traffic.
    if bidirectional:
        matrix[:, hotspot_node] *= hotspot_factor

    matrix = zero_diagonal(matrix)

    matrix *= total_demand / matrix.sum()

    validate_matrix(matrix)

    return matrix