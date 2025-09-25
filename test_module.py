# Basic tests compatible with FCC-style project
import os
import unittest
import pandas as pd
from sea_level_predictor import draw_plot, import_data

class SeaLevelPredictorTests(unittest.TestCase):
    def test_plot_file_created(self):
        fig = draw_plot()
        self.assertTrue(os.path.exists('sea_level_plot.png'))
        self.assertIsNotNone(fig)

    def test_dataset_has_expected_columns(self):
        df = import_data()
        for col in ['Year', 'CSIRO Adjusted Sea Level']:
            self.assertIn(col, df.columns)

if __name__ == '__main__':
    unittest.main()
