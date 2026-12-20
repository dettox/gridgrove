# test_gridgrove.py
"""
Tests for gridgrove module.
"""

import unittest
from gridgrove import gridgrove

class Testgridgrove(unittest.TestCase):
    """Test cases for gridgrove class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = gridgrove()
        self.assertIsInstance(instance, gridgrove)
        
    def test_run_method(self):
        """Test the run method."""
        instance = gridgrove()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
