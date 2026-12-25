import unittest
from pipeline import plan, validate

class PipelineTests(unittest.TestCase):
    def test_channels(self):
        for channel in ("food-globe", "christmas-hacks"):
            episode = plan(channel, "Example")
            self.assertEqual(episode["duration"], 75)
            self.assertGreaterEqual(episode["description"].count("#"), 20)
            self.assertLessEqual(len(episode["title"]), 100)
    def test_unapproved_rejected(self):
        with self.assertRaises(ValueError):
            validate(plan("food-globe", "Example"))
    def test_no_footage_rejected(self):
        episode = plan("food-globe", "Example")
        episode["review_approved"] = True
        with self.assertRaises(ValueError):
            validate(episode)
