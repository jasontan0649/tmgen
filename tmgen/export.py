"""
Traffic matrix export utilities.

This module provides functions for exporting traffic matrices to
commonly used file formats for further analysis and visualization.
"""

from __future__ import annotations

from pathlib import Path
import json

import numpy as np
import pandas as pd

from .exceptions import ExportError
from .utils import validate_matrix


def export_matrix(
    matrix: np.ndarray,
    filename: str,
    file_format: str | None = None,
    index: bool = False,
) -> None:
    """
    Export a traffic matrix to a file.

    Parameters
    ----------
    matrix : numpy.ndarray
        Traffic matrix.

    filename : str
        Output filename.

    file_format : str, optional
        Export format. If omitted, the format is inferred from the
        filename extension.

    index : bool, default=False
        Whether to include row indices for CSV and Excel exports.

    Raises
    ------
    ExportError
        If the export format is unsupported or the export fails.
    """

    validate_matrix(matrix)

    path = Path(filename)

    if file_format is None:
        file_format = path.suffix.lower().lstrip(".")

    file_format = file_format.lower()

    try:

        if file_format == "csv":
            df = pd.DataFrame(matrix)
            df.to_csv(path, index=index)

        elif file_format in ("xlsx", "excel"):
            df = pd.DataFrame(matrix)
            df.to_excel(path, index=index)

        elif file_format == "json":
            with open(path, "w", encoding="utf-8") as f:
                json.dump(matrix.tolist(), f, indent=4)

        elif file_format == "npy":
            np.save(path, matrix)

        else:
            raise ExportError(
                f"Unsupported export format: '{file_format}'."
            )

    except Exception as e:
        raise ExportError(str(e)) from e