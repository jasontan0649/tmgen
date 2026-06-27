"""
Core API for TMGen.

This module provides the primary interface for generating synthetic traffic
matrices using different traffic generation models.
"""

from __future__ import annotations

from typing import Optional

import numpy as np

from .exceptions import (
    InvalidParameterError,
    UnsupportedModelError,
)

from .random import generate_random
from .lognormal import generate_lognormal
from .gravity import generate_gravity
from .hotspot import generate_hotspot
from .elephant import generate_elephant


class TrafficMatrix:
    """
    Main interface for generating traffic matrices.
    """

    SUPPORTED_MODELS = {
        "random": generate_random,
        "lognormal": generate_lognormal,
        "gravity": generate_gravity,
        "hotspot": generate_hotspot,
        "elephant": generate_elephant,
    }

    @staticmethod
    def generate(
        nodes: int,
        model: str = "random",
        seed: Optional[int] = None,
        **kwargs,
    ) -> np.ndarray:
        """
        Generate a synthetic traffic matrix.

        Parameters
        ----------
        nodes : int
            Number of network nodes.

        model : str, default="random"
            Traffic generation model.

        seed : int, optional
            Random seed.

        **kwargs
            Additional parameters passed to the selected model.

        Returns
        -------
        numpy.ndarray
            Generated traffic matrix.
        """

        if not isinstance(model, str):
            raise InvalidParameterError("model", model)

        model = model.lower()

        if model not in TrafficMatrix.SUPPORTED_MODELS:
            raise UnsupportedModelError(model)

        generator = TrafficMatrix.SUPPORTED_MODELS[model]

        return generator(
            nodes=nodes,
            seed=seed,
            **kwargs,
        )

    @classmethod
    def supported_models(cls) -> list[str]:
        """
        Return all supported traffic generation models.
        """

        return sorted(cls.SUPPORTED_MODELS.keys())