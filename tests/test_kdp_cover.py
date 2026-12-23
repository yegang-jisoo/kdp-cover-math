import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from kdp_cover import cover_size, printed_pages, spine_text_ok, spine_width

class TestKdpCover(unittest.TestCase):
    def test_even_rounding(self):
        self.assertEqual(printed_pages(79), 80)
        self.assertEqual(printed_pages(300), 300)
    def test_cream_300(self):
        self.assertAlmostEqual(spine_width(300, "cream"), 0.75)
    def test_white_300(self):
        self.assertAlmostEqual(spine_width(300, "white"), 0.6756)
    def test_cover_6x9_cream_300(self):
        spine, w, h = cover_size(300, "cream", 6, 9)
        self.assertAlmostEqual(w, 0.125+6+0.75+6+0.125)
        self.assertAlmostEqual(h, 9.25)
    def test_spine_text(self):
        self.assertFalse(spine_text_ok(78))
        self.assertTrue(spine_text_ok(79))
    def test_invalid(self):
        with self.assertRaises(ValueError):
            printed_pages(0)

if __name__ == "__main__":
    unittest.main()
