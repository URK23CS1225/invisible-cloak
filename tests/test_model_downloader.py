"""Tests for model downloader."""
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.utils.model_downloader import ensure_model_exists


class TestModelDownloader(unittest.TestCase):
    """Test cases for model downloader."""
    
    def test_ensure_model_exists_with_config(self):
        """Test model existence check with valid config."""
        config = {
            'model': {
                'path': 'models/selfie_segmentation.tflite',
                'download_if_missing': True,
                'download_url': 'https://storage.googleapis.com/mediapipe-assets/selfie_segmentation.tflite'
            }
        }
        # This will attempt download if model doesn't exist
        result = ensure_model_exists(config)
        self.assertIsInstance(result, bool)


if __name__ == '__main__':
    unittest.main()
