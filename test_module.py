import unittest
import sea_level_predictor
import matplotlib as mpl

class LinePlotTestCase(unittest.TestCase):
    def setUp(self):
        self.ax = sea_level_predictor.draw_plot()

    def test_plot_title(self):
        actual = self.ax.get_title()
        expected = "Rise in Sea Level"
        self.assertEqual(actual, expected, "Expected line plot title to be 'Rise in Sea Level'")

    def test_plot_labels(self):
        actual = self.ax.get_xlabel()
        expected = "Year"
        self.assertEqual(actual, expected, "Expected line plot x-label to be 'Year'")
        actual = self.ax.get_ylabel()
        expected = "Sea Level (inches)"
        self.assertEqual(actual, expected, "Expected line plot y-label to be 'Sea Level (inches)'")

    def test_plot_data(self):
        # Verify scatter plot x and y data
        actual_x = self.ax.get_lines()[0].get_xdata().tolist()
        actual_y = self.ax.get_lines()[0].get_ydata().tolist()
        self.assertEqual(len(actual_x), 171, "Expected first line plot (all data) x values to stretch from 1880 to 2050")
        self.assertEqual(len(actual_y), 171, "Expected first line plot (all data) y values to stretch from 1880 to 2050")

    def test_plot_lines(self):
        lines = self.ax.get_lines()
        self.assertEqual(len(lines), 2, "Expected two lines of best fit to be drawn on the plot")

if __name__ == "__main__":
    unittest.main()