"""Tests for configuration loader."""
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.utils.config_loader import load_config


class TestConfigLoader(unittest.TestCase):
    """Test cases for config loader."""
    
    def test_load_config_exists(self):
        """Test loading existing config file."""
        config = load_config('config.yaml')
        self.assertIsNotNone(config)
        self.assertIn('camera', config)
        self.assertIn('model', config)
    
    def test_config_structure(self):
        """Test config has required fields."""
        config = load_config('config.yaml')
        self.assertIn('index', config['camera'])
        self.assertIn('path', config['model'])
        self.assertIn('window_name', config['display'])


if __name__ == '__main__':
    unittest.main()
