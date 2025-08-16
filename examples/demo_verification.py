#!/usr/bin/env python3
"""
Verification script to test the de Casteljau algorithm implementation
"""

import sys
from pathlib import Path
import numpy as np

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.algorithms.decasteljau import (
    subdecas, compute_bezier_curve, evaluate_bezier_point
)


def verify_subdivision():
    """
    Verification function to test the algorithm with a simple example
    """
    print("\nDe Casteljau Algorithm Verification")
    print("=" * 50)
    
    # Test with the example: cpoly = [0 1 2 3; 0 4 5 0]
    cpoly = np.array([[0, 1, 2, 3], [0, 4, 5, 0]])
    print("Test control polygon:")
    print(f"x: {cpoly[0, :]}")
    print(f"y: {cpoly[1, :]}")
    
    # One iteration should give us specific points
    x, y = compute_bezier_curve(cpoly, 1)
    print(f"\nAfter 1 iteration:")
    print(f"x: {x}")
    print(f"y: {y}")
    print("Expected x: [0 0.5 1 1.5 2 2.5 3]")
    print("Expected y: [0 2 3.25 3.375 3.5 2.5 0]")
    
    # Verify the subdivision step
    ud, ld = subdecas(cpoly)
    print(f"\nSubdivision results:")
    print(f"ud (upper): x={ud[0, :]}, y={ud[1, :]}")
    print(f"ld (lower): x={ld[0, :]}, y={ld[1, :]}")
    
    print("\n" + "=" * 50)
    print("Manual Verification of de Casteljau Algorithm:")
    print("=" * 50)
    
    # Manual calculation for verification
    t = 0.5
    b0 = cpoly[:, 0]  # (0, 0)
    b1 = cpoly[:, 1]  # (1, 4)
    b2 = cpoly[:, 2]  # (2, 5)
    b3 = cpoly[:, 3]  # (3, 0)
    
    print(f"\nOriginal control points:")
    print(f"b0 = {b0}")
    print(f"b1 = {b1}")
    print(f"b2 = {b2}")
    print(f"b3 = {b3}")
    
    # First level
    b10 = (1 - t) * b0 + t * b1
    b11 = (1 - t) * b1 + t * b2
    b12 = (1 - t) * b2 + t * b3
    
    print(f"\nFirst level (t={t}):")
    print(f"b^1_0 = {b10} (expected: [0.5, 2])")
    print(f"b^1_1 = {b11} (expected: [1.5, 4.5])")
    print(f"b^1_2 = {b12} (expected: [2.5, 2.5])")
    
    # Second level
    b20 = (1 - t) * b10 + t * b11
    b21 = (1 - t) * b11 + t * b12
    
    print(f"\nSecond level:")
    print(f"b^2_0 = {b20} (expected: [1, 3.25])")
    print(f"b^2_1 = {b21} (expected: [2, 3.5])")
    
    # Third level (final point at t=0.5)
    b30 = (1 - t) * b20 + t * b21
    
    print(f"\nThird level (curve point at t={t}):")
    print(f"b^3_0 = {b30} (expected: [1.5, 3.375])")
    
    # Test point evaluation
    print("\n" + "=" * 50)
    print("Testing point evaluation:")
    
    for t_val in [0, 0.25, 0.5, 0.75, 1.0]:
        point = evaluate_bezier_point(cpoly, t_val)
        print(f"t={t_val}: point = [{point[0]:.3f}, {point[1]:.3f}]")
    
    # Verify endpoints
    print("\nVerifying endpoints:")
    p0 = evaluate_bezier_point(cpoly, 0)
    p1 = evaluate_bezier_point(cpoly, 1)
    
    if np.allclose(p0, cpoly[:, 0]):
        print("✓ t=0 gives first control point")
    else:
        print("✗ t=0 does not give first control point")
    
    if np.allclose(p1, cpoly[:, -1]):
        print("✓ t=1 gives last control point")
    else:
        print("✗ t=1 does not give last control point")
    
    # Check subdivision meeting point
    print("\nVerifying subdivision meeting point:")
    p_half = evaluate_bezier_point(cpoly, 0.5)
    if np.allclose(p_half, ud[:, -1]) and np.allclose(p_half, ld[:, 0]):
        print("✓ Subdivision curves meet at t=0.5")
    else:
        print("✗ Subdivision curves do not meet properly")


def test_convergence():
    """Test that subdivision converges to the actual curve"""
    print("\n" + "=" * 50)
    print("Testing Convergence Properties")
    print("=" * 50)
    
    cpoly = np.array([[0, 1, 3, 4], [0, 3, 3, 0]])
    
    print("\nMaximum segment length after iterations:")
    for n in range(1, 7):
        x, y = compute_bezier_curve(cpoly, n)
        
        # Calculate maximum segment length
        dx = np.diff(x)
        dy = np.diff(y)
        distances = np.sqrt(dx**2 + dy**2)
        max_dist = np.max(distances)
        
        print(f"  Iteration {n}: {2**n} segments, max length = {max_dist:.6f}")
    
    print("\nNote: Maximum segment length should approximately halve with each iteration")


if __name__ == "__main__":
    verify_subdivision()
    test_convergence()