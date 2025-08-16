#!/usr/bin/env python3
"""
Main entry point for the Bézier curve visualization tool
"""

import argparse
import numpy as np
import sys
from pathlib import Path

# Add parent directory to path to allow imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.algorithms.decasteljau import compute_bezier_curve
from src.visualization.plotter import BezierPlotter
from src.utils.input_handler import InteractivePointSelector, ControlPolygonGenerator


def main():
    parser = argparse.ArgumentParser(
        description='Bézier curve visualization using de Casteljau subdivision'
    )
    
    parser.add_argument(
        '-m', '--iterations',
        type=int,
        default=6,
        help='Number of subdivision iterations (default: 6)'
    )
    
    parser.add_argument(
        '-i', '--interactive',
        action='store_true',
        help='Use interactive mode to select control points'
    )
    
    parser.add_argument(
        '-p', '--points',
        type=float,
        nargs='+',
        help='Control points as flat list: x1 y1 x2 y2 ...'
    )
    
    parser.add_argument(
        '-d', '--demo',
        choices=['cubic', 'higher', 'spiral', 'random'],
        help='Run demo with predefined curves'
    )
    
    parser.add_argument(
        '-s', '--save',
        type=str,
        help='Save figure to file'
    )
    
    parser.add_argument(
        '--no-show',
        action='store_true',
        help='Do not display the plot (useful with --save)'
    )
    
    parser.add_argument(
        '--compare',
        nargs='+',
        type=int,
        help='Compare different iteration counts'
    )
    
    args = parser.parse_args()
    
    # Get control polygon
    cpoly = None
    
    if args.interactive:
        selector = InteractivePointSelector()
        cpoly = selector.get_points()
        if cpoly is None:
            print("No points selected. Exiting.")
            return
    
    elif args.points:
        if len(args.points) % 2 != 0:
            print("Error: Points must be provided in pairs (x, y)")
            return
        points = np.array(args.points).reshape(-1, 2)
        cpoly = points.T
    
    elif args.demo:
        generator = ControlPolygonGenerator()
        if args.demo == 'cubic':
            curves = generator.generate_cubic_curves()
            cpoly = curves[0]  # Use first cubic curve
        elif args.demo == 'higher':
            curves = generator.generate_higher_degree_curves()
            cpoly = curves[0]  # Use first higher-degree curve
        elif args.demo == 'spiral':
            cpoly = generator.generate_spiral()
        elif args.demo == 'random':
            cpoly = generator.generate_random_polygon(degree=5)
    
    else:
        # Default example
        cpoly = np.array([[0, 1, 2, 3], [0, 4, 5, 0]])
        print("Using default cubic curve. Use -h for more options.")
    
    # Create plotter
    plotter = BezierPlotter()
    
    # Handle comparison mode
    if args.compare:
        fig = plotter.plot_subdivision_steps(cpoly, args.compare)
        if args.save:
            BezierPlotter.save_figure(fig, args.save)
        if not args.no_show:
            plotter.show()
    else:
        # Compute curve
        x, y = compute_bezier_curve(cpoly, args.iterations)
        
        # Plot
        degree = cpoly.shape[1] - 1
        title = f"De Casteljau Subdivision (degree={degree}, iterations={args.iterations})"
        fig, ax = plotter.plot_curve(x, y, cpoly, title=title)
        
        # Print statistics
        print(f"Control polygon: {cpoly.shape[1]} points")
        print(f"Degree: {degree}")
        print(f"Iterations: {args.iterations}")
        print(f"Curve points: {len(x)}")
        
        if args.save:
            BezierPlotter.save_figure(fig, args.save)
        
        if not args.no_show:
            plotter.show()


if __name__ == "__main__":
    main()