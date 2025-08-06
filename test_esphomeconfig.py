# test_esphomeconfig.py
"""
Tests for EsphomeConfig module.
"""

import unittest
from esphomeconfig import EsphomeConfig

class TestEsphomeConfig(unittest.TestCase):
    """Test cases for EsphomeConfig class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = EsphomeConfig()
        self.assertIsInstance(instance, EsphomeConfig)
        
    def test_run_method(self):
        """Test the run method."""
        instance = EsphomeConfig()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
