import numpy as np
import matplotlib.pyplot as plt


class InteractivePointSelector:
    """
    Interactive tool for selecting control points using matplotlib
    """

    def __init__(self, xlim=(0, 10), ylim=(0, 10)):
        """
        Initialize the interactive point selector

        Args:
            xlim: Tuple for x-axis limits
            ylim: Tuple for y-axis limits
        """
        self.xlim = xlim
        self.ylim = ylim
        self.points = []
        self.line = None
        self.fig = None
        self.ax = None

    def get_points(self, n=None):
        """
        Interactive function to get control points by clicking

        Args:
            n: Number of points to get (None for unlimited until right-click)

        Returns:
            cpoly: 2×n control polygon
        """
        print("Click to add control points. Right-click or press Enter to finish.")
        if n:
            print(f"Expecting {n} points.")

        self.fig, self.ax = plt.subplots(figsize=(10, 8))
        self.ax.set_xlim(self.xlim)
        self.ax.set_ylim(self.ylim)
        self.ax.set_xlabel("x")
        self.ax.set_ylabel("y")
        self.ax.set_title("Click to add control points")
        self.ax.grid(True, alpha=0.3)

        self.points = []
        self.line = None

        def onclick(event):
            if event.inaxes != self.ax:
                return

            if event.button == 1:  # Left click
                if n is None or len(self.points) < n:
                    self.points.append([event.xdata, event.ydata])
                    self.ax.plot(event.xdata, event.ydata, "go", markersize=8)

                    # Update control polygon
                    if len(self.points) > 1:
                        if self.line:
                            self.line.remove()
                        pts = np.array(self.points)
                        (self.line,) = self.ax.plot(
                            pts[:, 0], pts[:, 1], "g-", linewidth=2
                        )

                    self.fig.canvas.draw()

                    if n is not None and len(self.points) == n:
                        plt.close()
            elif event.button == 3:  # Right click
                plt.close()

        self.fig.canvas.mpl_connect("button_press_event", onclick)
        plt.show()

        if len(self.points) > 0:
            cpoly = np.array(self.points).T
            return cpoly
        else:
            return None


class ControlPolygonGenerator:
    """
    Generate various test control polygons
    """

    @staticmethod
    def generate_cubic_curves():
        """
        Generate a set of cubic Bézier curve control polygons

        Returns:
            List of control polygons
        """
        return [
            np.array([[0, 1, 2, 3], [0, 4, 5, 0]]),
            np.array([[0, 1, 3, 4], [-2, 2, -2, 0]]),
            np.array([[3, 0, 4, 1], [0, 3, 3, 0]]),
            np.array([[4, 0, 4, 0], [0, 1, 1, 0]]),
            np.array([[4, 0, 6, 2], [0, 6, 6, 0]]),
        ]

    @staticmethod
    def generate_higher_degree_curves():
        """
        Generate a set of higher-degree Bézier curve control polygons

        Returns:
            List of control polygons
        """
        return [
            np.array([[1, 2, 3, 4, 5, 6], [0, 4, 3, 6, 4, 0]]),
            np.array(
                [
                    [2.9255, 0.9333, 2.6161, 6.6779, 9.0571, 7.1809],
                    [1.7041, 3.9307, 7.2510, 7.7979, 4.4385, 2.0361],
                ]
            ),
            np.array(
                [
                    [1.3832, 9.7044, 4.9161, 1.6460, 7.2664, 8.9307, 7.2372, 3.8650],
                    [0.9768, 8.9458, 9.8064, 8.7565, 0.6325, 1.3554, 5.4174, 3.9716],
                ]
            ),
        ]

    @staticmethod
    def generate_random_polygon(degree, xrange=(0, 10), yrange=(0, 10), seed=None):
        """
        Generate a random control polygon

        Args:
            degree: Degree of the Bézier curve
            xrange: Range for x-coordinates
            yrange: Range for y-coordinates
            seed: Random seed for reproducibility

        Returns:
            Control polygon (2×(degree+1) array)
        """
        if seed is not None:
            np.random.seed(seed)

        n_points = degree + 1
        x = np.random.uniform(xrange[0], xrange[1], n_points)
        y = np.random.uniform(yrange[0], yrange[1], n_points)

        return np.array([x, y])

    @staticmethod
    def generate_spiral(n_points=8, turns=2):
        """
        Generate a spiral-like control polygon

        Args:
            n_points: Number of control points
            turns: Number of spiral turns

        Returns:
            Control polygon
        """
        theta = np.linspace(0, turns * 2 * np.pi, n_points)
        r = np.linspace(0.5, 5, n_points)

        x = r * np.cos(theta) + 5
        y = r * np.sin(theta) + 5

        return np.array([x, y])

