"""
Custom exception classes for TMGen.

This module defines all package-specific exceptions used throughout TMGen.
Users may catch the base ``TMGenError`` to handle all TMGen-related errors,
or catch more specific exceptions when finer-grained error handling is needed.
"""


class TMGenError(Exception):
    """
    Base exception for all TMGen errors.
    """

    pass


class UnsupportedModelError(TMGenError):
    """
    Raised when an unsupported traffic generation model is requested.
    """

    def __init__(self, model: str):
        self.model = model
        super().__init__(
            f"Unsupported traffic generation model: '{model}'."
        )


class InvalidNodeCountError(TMGenError):
    """
    Raised when the specified number of network nodes is invalid.
    """

    def __init__(self, nodes: int):
        self.nodes = nodes
        super().__init__(
            f"Invalid node count ({nodes}). "
            "The number of nodes must be greater than 1."
        )


class InvalidParameterError(TMGenError):
    """
    Raised when an invalid parameter value is supplied.
    """

    def __init__(self, parameter: str, value):
        self.parameter = parameter
        self.value = value
        super().__init__(
            f"Invalid value for parameter '{parameter}': {value!r}."
        )


class InvalidMatrixError(TMGenError):
    """
    Raised when a traffic matrix is malformed or invalid.
    """

    def __init__(self, message: str = "Invalid traffic matrix."):
        super().__init__(message)


class ExportError(TMGenError):
    """
    Raised when exporting a traffic matrix fails.
    """

    def __init__(self, message: str = "Failed to export traffic matrix."):
        super().__init__(message)