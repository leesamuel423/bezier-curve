#!/usr/bin/env python3
"""
Unit tests for utility functions
"""

import unittest
import numpy as np
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.utils.input_handler import ControlPolygonGenerator


class TestControlPolygonGenerator(unittest.TestCase):
    
    def test_generate_cubic_curves(self):
        """Test generation of cubic curves"""
        curves = ControlPolygonGenerator.generate_cubic_curves()
        
        # Should return a list
        self.assertIsInstance(curves, list)
        self.assertGreater(len(curves), 0)
        
        # Each curve should be cubic (4 control points)
        for curve in curves:
            self.assertIsInstance(curve, np.ndarray)
            self.assertEqual(curve.shape, (2, 4))
    
    def test_generate_higher_degree_curves(self):
        """Test generation of higher degree curves"""
        curves = ControlPolygonGenerator.generate_higher_degree_curves()
        
        # Should return a list
        self.assertIsInstance(curves, list)
        self.assertGreater(len(curves), 0)
        
        # Each curve should have more than 4 control points
        for curve in curves:
            self.assertIsInstance(curve, np.ndarray)
            self.assertEqual(curve.shape[0], 2)  # 2D points
            self.assertGreater(curve.shape[1], 4)  # More than cubic
    
    def test_generate_random_polygon(self):
        """Test random polygon generation"""
        # Test with different degrees
        for degree in [2, 3, 5, 10]:
            cpoly = ControlPolygonGenerator.generate_random_polygon(degree)
            
            # Check shape
            self.assertEqual(cpoly.shape, (2, degree + 1))
            
            # Check that points are within specified range
            self.assertTrue(np.all(cpoly[0, :] >= 0))
            self.assertTrue(np.all(cpoly[0, :] <= 10))
            self.assertTrue(np.all(cpoly[1, :] >= 0))
            self.assertTrue(np.all(cpoly[1, :] <= 10))
    
    def test_random_polygon_with_seed(self):
        """Test that random generation with seed is reproducible"""
        cpoly1 = ControlPolygonGenerator.generate_random_polygon(degree=5, seed=42)
        cpoly2 = ControlPolygonGenerator.generate_random_polygon(degree=5, seed=42)
        
        # Should be identical
        np.testing.assert_array_equal(cpoly1, cpoly2)
        
        # Different seed should give different result
        cpoly3 = ControlPolygonGenerator.generate_random_polygon(degree=5, seed=43)
        self.assertFalse(np.array_equal(cpoly1, cpoly3))
    
    def test_random_polygon_custom_range(self):
        """Test random polygon with custom range"""
        xrange = (-5, 5)
        yrange = (-10, 10)
        cpoly = ControlPolygonGenerator.generate_random_polygon(
            degree=4, xrange=xrange, yrange=yrange
        )
        
        # Check that points are within specified range
        self.assertTrue(np.all(cpoly[0, :] >= xrange[0]))
        self.assertTrue(np.all(cpoly[0, :] <= xrange[1]))
        self.assertTrue(np.all(cpoly[1, :] >= yrange[0]))
        self.assertTrue(np.all(cpoly[1, :] <= yrange[1]))
    
    def test_generate_spiral(self):
        """Test spiral generation"""
        cpoly = ControlPolygonGenerator.generate_spiral(n_points=8, turns=2)
        
        # Check shape
        self.assertEqual(cpoly.shape, (2, 8))
        
        # Check that it's centered around (5, 5)
        center_x = np.mean(cpoly[0, :])
        center_y = np.mean(cpoly[1, :])
        self.assertAlmostEqual(center_x, 5, delta=2)
        self.assertAlmostEqual(center_y, 5, delta=2)
    
    def test_spiral_different_parameters(self):
        """Test spiral with different parameters"""
        # Test with different number of points
        for n_points in [4, 6, 10, 20]:
            cpoly = ControlPolygonGenerator.generate_spiral(n_points=n_points)
            self.assertEqual(cpoly.shape[1], n_points)
        
        # Test with different number of turns
        cpoly1 = ControlPolygonGenerator.generate_spiral(n_points=10, turns=1)
        cpoly2 = ControlPolygonGenerator.generate_spiral(n_points=10, turns=3)
        
        # More turns should create a wider spiral (larger spread in points)
        spread1 = np.max(cpoly1[0, :]) - np.min(cpoly1[0, :])
        spread2 = np.max(cpoly2[0, :]) - np.min(cpoly2[0, :])
        
        # With same number of points, the spread should be similar
        # (radius increases linearly regardless of turns)
        self.assertAlmostEqual(spread1, spread2, delta=1)


class TestPolygonProperties(unittest.TestCase):
    
    def test_all_generated_polygons_valid(self):
        """Test that all generated polygons are valid for Bézier curves"""
        generator = ControlPolygonGenerator()
        
        # Collect all test polygons
        all_polygons = []
        all_polygons.extend(generator.generate_cubic_curves())
        all_polygons.extend(generator.generate_higher_degree_curves())
        all_polygons.append(generator.generate_random_polygon(degree=5))
        all_polygons.append(generator.generate_spiral())
        
        for cpoly in all_polygons:
            # Check that it's a 2D array
            self.assertEqual(cpoly.shape[0], 2)
            
            # Check that it has at least 2 points (minimum for a curve)
            self.assertGreaterEqual(cpoly.shape[1], 2)
            
            # Check that values are finite
            self.assertTrue(np.all(np.isfinite(cpoly)))
            
            # Check that it's not all the same point
            if cpoly.shape[1] > 1:
                self.assertFalse(
                    np.all(cpoly[:, 0:1] == cpoly),
                    "All points are identical"
                )


if __name__ == '__main__':
    unittest.main()