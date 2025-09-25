from sea_level_predictor import draw_plot

if __name__ == "__main__":
    draw_plot()

    # Run tests if available
    try:
        import unittest
        import test_module
        unittest.main(module=test_module, exit=False)
    except Exception as e:
        print("Unit tests not executed:", e)
