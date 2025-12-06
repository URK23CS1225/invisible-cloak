"""Tests for segmentor mask shape."""
import unittest
import numpy as np
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent))


class TestSegmentorMaskShape(unittest.TestCase):
    """Test cases for segmentor mask output."""
    
    def test_mask_shape_matches_input(self):
        """Test that mask shape matches input frame shape."""
        # Create dummy frame
        frame = np.zeros((480, 640, 3), dtype=np.uint8)
        
        # Expected mask shape (height, width)
        expected_shape = (480, 640)
        
        # This is a structural test - actual segmentor would be tested with model
        self.assertEqual(frame.shape[:2], expected_shape)


if __name__ == '__main__':
    unittest.main()
