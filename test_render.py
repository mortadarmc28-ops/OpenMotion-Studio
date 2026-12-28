import unittest
from render import frame


class SceneTests(unittest.TestCase):
    def test_frames(self):
        for name in ("thunder", "blindspot"):
            for t in (0, 2.35, 7.4, 16.38, 19.96):
                with self.subTest(scene=name, time=t):
                    image = frame(name, t)
                    self.assertEqual(image.size, (1920, 1080))
                    self.assertEqual(image.mode, "RGB")
                    self.assertGreater(image.getextrema()[0][1] - image.getextrema()[0][0], 50)

    def test_repeatable(self):
        self.assertEqual(frame("thunder", 4).tobytes(), frame("thunder", 4).tobytes())

    def test_unknown(self):
        with self.assertRaises(ValueError):
            frame("missing", 0)
