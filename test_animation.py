import os
import unittest
from animation import create_animation

class TestAnimation(unittest.TestCase):
    def test_animation_creation(self):
        filename = "test_output.gif"
        if os.path.exists(filename):
            os.remove(filename)

        create_animation(filename)

        self.assertTrue(os.path.exists(filename), "Animation file was not created")
        self.assertGreater(os.path.getsize(filename), 0, "Animation file is empty")

        # Cleanup
        if os.path.exists(filename):
            os.remove(filename)

if __name__ == '__main__':
    unittest.main()
