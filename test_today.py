import unittest

from today import fit_art_height


class FitArtHeightTests(unittest.TestCase):
    def test_downsamples_art_across_its_full_height(self):
        art = ["top", "upper", "middle", "lower", "bottom"]

        self.assertEqual(["top", "middle", "bottom"], fit_art_height(art, 3))

    def test_keeps_art_when_it_fits(self):
        art = ["top", "bottom"]

        self.assertIs(art, fit_art_height(art, 3))

    def test_single_row_uses_the_middle_of_the_art(self):
        art = ["top", "middle", "bottom"]

        self.assertEqual(["middle"], fit_art_height(art, 1))


if __name__ == "__main__":
    unittest.main()
