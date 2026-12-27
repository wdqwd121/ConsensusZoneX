# test_consensuszonex.py
"""
Tests for ConsensusZoneX module.
"""

import unittest
from consensuszonex import ConsensusZoneX

class TestConsensusZoneX(unittest.TestCase):
    """Test cases for ConsensusZoneX class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = ConsensusZoneX()
        self.assertIsInstance(instance, ConsensusZoneX)
        
    def test_run_method(self):
        """Test the run method."""
        instance = ConsensusZoneX()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
