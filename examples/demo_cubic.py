#!/usr/bin/env python3
"""
Demo script showing cubic Bézier curves
"""

import sys
from pathlib import Path
import numpy as np

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.algorithms.decasteljau import compute_bezier_curve
from src.visualization.plotter import BezierPlotter
from src.utils.input_handler import ControlPolygonGenerator


def main():
    """Run cubic Bézier curve demonstrations"""
    print("Cubic Bézier Curve Demonstrations")
    print("=" * 50)
    
    # Get cubic curves
    generator = ControlPolygonGenerator()
    curves = generator.generate_cubic_curves()
    
    plotter = BezierPlotter()
    
    for i, cpoly in enumerate(curves, 1):
        print(f"\nCurve {i}:")
        print(f"Control points X: {cpoly[0, :]}")
        print(f"Control points Y: {cpoly[1, :]}")
        
        # Compute curve with 6 iterations
        x, y = compute_bezier_curve(cpoly, 6)
        
        # Plot
        title = f"Cubic Bézier Curve {i}"
        fig, ax = plotter.plot_curve(x, y, cpoly, title=title)
        
        # Save figure
        filename = f"cubic_curve_{i}.png"
        BezierPlotter.save_figure(fig, filename)
        
        print(f"Generated {len(x)} points")
        print(f"Saved to {filename}")
    
    # Show comparison of different iteration levels
    print("\n" + "=" * 50)
    print("Comparing different subdivision levels")
    
    test_cpoly = curves[0]  # Use first curve
    fig = plotter.plot_subdivision_steps(test_cpoly, [1, 2, 4, 6])
    BezierPlotter.save_figure(fig, "cubic_subdivisions.png")
    print("Subdivision comparison saved to cubic_subdivisions.png")
    
    plotter.show()


if __name__ == "__main__":
    main()