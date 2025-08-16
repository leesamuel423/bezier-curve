# Bézier Curve Visualization Tool

A Python implementation of the de Casteljau subdivision algorithm for Bézier curve visualization. This tool provides an efficient way to compute and visualize Bézier curves of arbitrary degree through recursive subdivision.

## Features

- **De Casteljau Algorithm**: Robust implementation of the de Casteljau subdivision algorithm
- **Interactive Mode**: Click to create control points and visualize curves in real-time
- **Multiple Curve Types**: Support for curves of any degree (linear, quadratic, cubic, and higher)
- **Visualization Tools**: Compare different subdivision levels side-by-side
- **Comprehensive Testing**: Unit tests for algorithm verification
- **Example Generators**: Built-in generators for various curve types (cubic, spiral, random)

## Screenshots

### Demo Examples

![Demo 1](public/demo1.png)

![Demo 2](public/deno2.png)

![Demo 3](public/demo3.png)

![Demo 4](public/demo4.png)

## Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Setup

1. Clone the repository:
```bash
git clone https://github.com/yourusername/bezier-curve.git
cd bezier-curve
```

2. Install dependencies:
```bash
make install
```

Or manually:
```bash
pip install -r requirements.txt
```

## Quick Start

### Basic Usage

Run with default cubic curve:
```bash
make run
```

Or directly:
```bash
python src/main.py
```

### Interactive Mode

Click to add control points:
```bash
make interactive
```

### Run Demos

```bash
make demo           # Cubic curves
make demo-higher    # Higher-degree curves
make demo-spiral    # Spiral curve
make demo-random    # Random curve
```

## Command Line Interface

The main program supports various command-line options:

```bash
python src/main.py [OPTIONS]
```

### Options

- `-m, --iterations N`: Number of subdivision iterations (default: 6)
- `-i, --interactive`: Use interactive mode to select control points
- `-p, --points X1 Y1 X2 Y2 ...`: Specify control points directly
- `-d, --demo TYPE`: Run demo with predefined curves (cubic/higher/spiral/random)
- `-s, --save FILENAME`: Save figure to file
- `--no-show`: Don't display the plot (useful with --save)
- `--compare N1 N2 ...`: Compare different iteration counts

### Examples

Custom control points:
```bash
python src/main.py -p 0 0 2 4 4 4 6 0
```

Compare subdivision levels:
```bash
python src/main.py --demo cubic --compare 1 2 4 6
```

Save figure without displaying:
```bash
python src/main.py --demo spiral -s spiral.png --no-show
```

## Makefile Commands

| Command | Description |
|---------|-------------|
| `make help` | Show available commands |
| `make install` | Install required dependencies |
| `make run` | Run with default settings |
| `make interactive` | Run in interactive mode |
| `make demo` | Run cubic curve demo |
| `make demo-higher` | Run higher-degree curve demo |
| `make demo-spiral` | Run spiral curve demo |
| `make test` | Run all unit tests |
| `make test-algo` | Run algorithm tests only |
| `make test-utils` | Run utility tests only |
| `make verify` | Run verification script |
| `make examples` | Run all example scripts |
| `make clean` | Remove generated files |

## API Usage

### Basic Example

```python
import numpy as np
from src.algorithms.decasteljau import compute_bezier_curve
from src.visualization.plotter import BezierPlotter

# Define control points
control_polygon = np.array([
    [0, 1, 2, 3],  # x-coordinates
    [0, 4, 5, 0]   # y-coordinates
])

# Compute curve with 6 subdivision iterations
x, y = compute_bezier_curve(control_polygon, iterations=6)

# Visualize
plotter = BezierPlotter()
fig, ax = plotter.plot_curve(x, y, control_polygon, 
                             title="Cubic Bézier Curve")
plotter.show()
```

### Interactive Point Selection

```python
from src.utils.input_handler import InteractivePointSelector

selector = InteractivePointSelector()
control_polygon = selector.get_points()  # Click to add points
```

### Generate Test Curves

```python
from src.utils.input_handler import ControlPolygonGenerator

generator = ControlPolygonGenerator()

# Predefined cubic curves
cubic_curves = generator.generate_cubic_curves()

# Random curve of degree 5
random_curve = generator.generate_random_polygon(degree=5)

# Spiral curve
spiral_curve = generator.generate_spiral(n_points=8, turns=2)
```

## Algorithm Details

### De Casteljau Subdivision

The de Casteljau algorithm recursively subdivides a Bézier curve at parameter t=0.5, creating two new Bézier curves that together form the original curve. This process can be repeated to achieve any desired level of refinement.

Key properties:
- **Stability**: Numerically stable for curves of any degree
- **Local Control**: Changes to control points have local effect
- **Convergence**: Subdivision converges to the true curve
- **Efficiency**: O(n²) complexity per subdivision step

### Mathematical Background

For a Bézier curve of degree n with control points P₀, P₁, ..., Pₙ, the de Casteljau algorithm computes intermediate points:

```
b₍ᵢ⁾ʲ = (1-t)·b₍ᵢ⁾ʲ⁻¹ + t·b₍ᵢ₊₁⁾ʲ⁻¹
```

Where:
- j = 1, 2, ..., n (recursion level)
- i = 0, 1, ..., n-j (point index)
- b₍ᵢ⁾⁰ = Pᵢ (original control points)

## Testing

Run all tests:
```bash
make test
```

Run specific test suites:
```bash
python -m unittest tests.test_decasteljau -v
python -m unittest tests.test_utils -v
```

Run verification script:
```bash
make verify
```

## Acknowledgments

- Based on the de Casteljau algorithm for Bézier curve evaluation
- Inspired by computational geometry and computer graphics applications
- Built with NumPy and Matplotlib

## References
- de Casteljau, P. (1959). "Outillages méthodes calcul", André Citroën Automobiles SA, Paris
- Farin, G. (2002). "Curves and Surfaces for CAGD: A Practical Guide", Morgan Kaufmann
- Piegl, L., & Tiller, W. (1997). "The NURBS Book", Springer-Verlag
