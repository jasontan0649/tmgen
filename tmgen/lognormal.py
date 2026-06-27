"""
Log-normal traffic matrix generator.

This module implements a log-normal traffic model in which each
source-destination pair is independently sampled from a log-normal
distribution.

The log-normal model is widely used in networking research because
network traffic often exhibits a heavy-tailed distribution, where many
flows are relatively small while a few flows are significantly larger.

References
----------
A. Feldmann, A. C. Gilbert, P. Huang, and W. Willinger,
"Dynamics of IP Traffic: A Study of the Role of Variability and the Impact
of Control," ACM SIGCOMM, 1999.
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


def generate_lognormal(
    nodes: int,
    mean: float = 0.0,
    sigma: float = 1.0,
    seed: int | None = None,
) -> np.ndarray:
    """
    Generate a log-normal traffic matrix.

    Parameters
    ----------
    nodes : int
        Number of network nodes.

    mean : float, default=0.0
        Mean of the underlying normal distribution.

    sigma : float, default=1.0
        Standard deviation of the underlying normal distribution.
        Must be greater than zero.

    seed : int, optional
        Random seed for reproducibility.

    Returns
    -------
    numpy.ndarray
        A square traffic matrix with zero self-traffic.

    Notes
    -----
    Larger values of ``sigma`` produce more skewed traffic matrices,
    containing a greater number of high-demand flows.
    """

    validate_node_count(nodes)

    if not isinstance(mean, (int, float)):
        raise InvalidParameterError("mean", mean)

    if not isinstance(sigma, (int, float)):
        raise InvalidParameterError("sigma", sigma)

    if sigma <= 0:
        raise InvalidParameterError("sigma", sigma)

    rng = create_rng(seed)

    matrix = rng.lognormal(
        mean=mean,
        sigma=sigma,
        size=(nodes, nodes),
    )

    matrix = zero_diagonal(matrix)

    validate_matrix(matrix)

    return matrix