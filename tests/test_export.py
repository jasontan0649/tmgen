"""
Unit tests for TMGen export utilities.
"""

import json
import tempfile
import unittest
from pathlib import Path

import numpy as np

from tmgen.export import export_matrix
from tmgen.exceptions import ExportError


class TestExportMatrix(unittest.TestCase):

    def setUp(self):
        self.matrix = np.array([
            [0.0, 1.0, 2.0],
            [3.0, 0.0, 4.0],
            [5.0, 6.0, 0.0],
        ])

        self.temp_dir = tempfile.TemporaryDirectory()

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_export_csv(self):
        filename = Path(self.temp_dir.name) / "traffic.csv"

        export_matrix(self.matrix, str(filename))

        self.assertTrue(filename.exists())

    def test_export_excel(self):
        filename = Path(self.temp_dir.name) / "traffic.xlsx"

        export_matrix(self.matrix, str(filename))

        self.assertTrue(filename.exists())

    def test_export_json(self):
        filename = Path(self.temp_dir.name) / "traffic.json"

        export_matrix(self.matrix, str(filename))

        self.assertTrue(filename.exists())

        with open(filename, "r", encoding="utf-8") as f:
            data = json.load(f)

        self.assertEqual(len(data), 3)
        self.assertEqual(data[0][1], 1.0)

    def test_export_npy(self):
        filename = Path(self.temp_dir.name) / "traffic.npy"

        export_matrix(self.matrix, str(filename))

        self.assertTrue(filename.exists())

        loaded = np.load(filename)

        np.testing.assert_array_equal(
            loaded,
            self.matrix,
        )

    def test_invalid_format(self):
        filename = Path(self.temp_dir.name) / "traffic.invalid"

        with self.assertRaises(ExportError):
            export_matrix(
                self.matrix,
                str(filename),
            )


if __name__ == "__main__":
    unittest.main()