"""Unit test for emotion detector."""

import unittest
from EmotionDetection import emotion_detector


class TestEmotionDetector(unittest.TestCase):
    """Test emotion outputs."""

    def test_joy(self):
        self.assertEqual(
            emotion_detector("I am glad this happened")
            ["dominant_emotion"],
            "joy"
        )

    def test_anger(self):
        self.assertEqual(
            emotion_detector("I am really mad about this")
            ["dominant_emotion"],
            "anger"
        )

    def test_disgust(self):
        self.assertEqual(
            emotion_detector("I feel disgusted")
            ["dominant_emotion"],
            "disgust"
        )

    def test_sadness(self):
        self.assertEqual(
            emotion_detector("I am sad")
            ["dominant_emotion"],
            "sadness"
        )

    def test_fear(self):
        self.assertEqual(
            emotion_detector("I am afraid")
            ["dominant_emotion"],
            "fear"
        )


if __name__ == "__main__":
    unittest.main()