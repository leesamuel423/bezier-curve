#!/usr/bin/env python3
"""
Unit tests for de Casteljau algorithm implementation
"""

import unittest
import numpy as np
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.algorithms.decasteljau import (
    subdecas, subdivstep, itersubdiv, makelist, 
    compute_bezier_curve, evaluate_bezier_point
)


class TestDeCasteljau(unittest.TestCase):
    
    def setUp(self):
        """Set up test fixtures"""
        # Test control polygon from the original example
        self.cpoly_cubic = np.array([[0, 1, 2, 3], [0, 4, 5, 0]])
        
        # Simple linear control polygon
        self.cpoly_linear = np.array([[0, 1], [0, 1]])
        
        # Quadratic control polygon
        self.cpoly_quadratic = np.array([[0, 1, 2], [0, 2, 0]])
    
    def test_subdecas_cubic(self):
        """Test subdivision of cubic curve"""
        ud, ld = subdecas(self.cpoly_cubic)
        
        # Check shapes
        self.assertEqual(ud.shape, (2, 4))
        self.assertEqual(ld.shape, (2, 4))
        
        # Check that first point of ud equals first control point
        np.testing.assert_array_almost_equal(ud[:, 0], self.cpoly_cubic[:, 0])
        
        # Check that last point of ld equals last control point
        np.testing.assert_array_almost_equal(ld[:, -1], self.cpoly_cubic[:, -1])
        
        # Check that last point of ud equals first point of ld (they meet at t=0.5)
        np.testing.assert_array_almost_equal(ud[:, -1], ld[:, 0])
    
    def test_subdecas_expected_values(self):
        """Test subdivision produces expected values for known example"""
        ud, ld = subdecas(self.cpoly_cubic)
        
        # Expected values from manual calculation at t=0.5
        # ud should be: (0,0), (0.5,2), (1,3.25), (1.5,3.375)
        expected_ud = np.array([
            [0, 0.5, 1, 1.5],
            [0, 2, 3.25, 3.375]
        ])
        
        # ld should be: (1.5,3.375), (2,3.5), (2.5,2.5), (3,0)
        expected_ld = np.array([
            [1.5, 2, 2.5, 3],
            [3.375, 3.5, 2.5, 0]
        ])
        
        np.testing.assert_array_almost_equal(ud, expected_ud)
        np.testing.assert_array_almost_equal(ld, expected_ld)
    
    def test_subdivstep_single_polygon(self):
        """Test subdivision step with single polygon"""
        result = subdivstep(self.cpoly_cubic)
        
        # Should produce 2 polygons
        self.assertEqual(result.shape, (2, 4, 2))
        
        # First polygon should be ud
        ud, _ = subdecas(self.cpoly_cubic)
        np.testing.assert_array_almost_equal(result[:, :, 0], ud)
    
    def test_itersubdiv(self):
        """Test iterative subdivision"""
        # Test 1 iteration
        result1 = itersubdiv(self.cpoly_cubic, 1)
        self.assertEqual(result1.shape, (2, 4, 2))  # 2^1 = 2 polygons
        
        # Test 2 iterations
        result2 = itersubdiv(self.cpoly_cubic, 2)
        self.assertEqual(result2.shape, (2, 4, 4))  # 2^2 = 4 polygons
        
        # Test 3 iterations
        result3 = itersubdiv(self.cpoly_cubic, 3)
        self.assertEqual(result3.shape, (2, 4, 8))  # 2^3 = 8 polygons
    
    def test_makelist(self):
        """Test concatenation of control polygons"""
        lpoly = itersubdiv(self.cpoly_cubic, 1)
        lnodes = makelist(lpoly)
        
        # For cubic (degree 3) with 2 polygons: 3*2 + 1 = 7 points
        self.assertEqual(lnodes.shape, (2, 7))
        
        # Check continuity: polygons should connect
        # First polygon's last point should equal second polygon's first point
        ud, ld = subdecas(self.cpoly_cubic)
        np.testing.assert_array_almost_equal(ud[:, -1], ld[:, 0])
    
    def test_compute_bezier_curve(self):
        """Test main curve computation function"""
        x, y = compute_bezier_curve(self.cpoly_cubic, 1)
        
        # Should produce 7 points for cubic with 1 iteration
        self.assertEqual(len(x), 7)
        self.assertEqual(len(y), 7)
        
        # Check endpoints
        self.assertAlmostEqual(x[0], 0)
        self.assertAlmostEqual(y[0], 0)
        self.assertAlmostEqual(x[-1], 3)
        self.assertAlmostEqual(y[-1], 0)
    
    def test_linear_bezier(self):
        """Test that linear Bézier produces a straight line"""
        x, y = compute_bezier_curve(self.cpoly_linear, 3)
        
        # All points should lie on the line y = x
        for xi, yi in zip(x, y):
            self.assertAlmostEqual(xi, yi)
    
    def test_evaluate_bezier_point(self):
        """Test single point evaluation on curve"""
        # Test at t=0 (should be first control point)
        point = evaluate_bezier_point(self.cpoly_cubic, 0)
        np.testing.assert_array_almost_equal(point, self.cpoly_cubic[:, 0])
        
        # Test at t=1 (should be last control point)
        point = evaluate_bezier_point(self.cpoly_cubic, 1)
        np.testing.assert_array_almost_equal(point, self.cpoly_cubic[:, -1])
        
        # Test at t=0.5
        point = evaluate_bezier_point(self.cpoly_cubic, 0.5)
        # Should be the meeting point of subdivision
        ud, ld = subdecas(self.cpoly_cubic)
        np.testing.assert_array_almost_equal(point, ud[:, -1])
        np.testing.assert_array_almost_equal(point, ld[:, 0])
    
    def test_subdivision_convergence(self):
        """Test that subdivision converges to the curve"""
        # With more iterations, adjacent points should get closer
        _, _, = compute_bezier_curve(self.cpoly_cubic, 1)
        x2, y2 = compute_bezier_curve(self.cpoly_cubic, 2)
        x3, y3 = compute_bezier_curve(self.cpoly_cubic, 3)
        
        # Calculate maximum distance between adjacent points
        def max_segment_length(x, y):
            dx = np.diff(x)
            dy = np.diff(y)
            distances = np.sqrt(dx**2 + dy**2)
            return np.max(distances)
        
        max_dist2 = max_segment_length(x2, y2)
        max_dist3 = max_segment_length(x3, y3)
        
        # Each iteration should roughly halve the maximum segment length
        self.assertLess(max_dist3, max_dist2)
    
    def test_degree_preservation(self):
        """Test that subdivision preserves the degree of the curve"""
        # Test with different degree curves
        for cpoly in [self.cpoly_linear, self.cpoly_quadratic, self.cpoly_cubic]:
            degree = cpoly.shape[1] - 1
            ud, ld = subdecas(cpoly)
            
            # Both subdivided polygons should have same number of points
            self.assertEqual(ud.shape[1], cpoly.shape[1])
            self.assertEqual(ld.shape[1], cpoly.shape[1])
            
            # Therefore same degree
            self.assertEqual(ud.shape[1] - 1, degree)
            self.assertEqual(ld.shape[1] - 1, degree)


class TestEdgeCases(unittest.TestCase):
    
    def test_single_point_subdivision(self):
        """Test subdivision with very small iterations"""
        cpoly = np.array([[0, 1, 2], [0, 1, 0]])
        x, y = compute_bezier_curve(cpoly, 0)
        
        # With 0 iterations, should just return control points
        self.assertEqual(len(x), 3)
        np.testing.assert_array_almost_equal(x, cpoly[0, :])
        np.testing.assert_array_almost_equal(y, cpoly[1, :])
    
    def test_collinear_control_points(self):
        """Test with collinear control points"""
        cpoly = np.array([[0, 1, 2, 3], [0, 1, 2, 3]])
        x, y = compute_bezier_curve(cpoly, 3)
        
        # All generated points should be collinear
        # Check that all points lie on the line y = x
        for xi, yi in zip(x, y):
            self.assertAlmostEqual(xi, yi, places=10)


if __name__ == '__main__':
    unittest.main()