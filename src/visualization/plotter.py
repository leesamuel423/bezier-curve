import matplotlib.pyplot as plt
import numpy as np


class BezierPlotter:
    """
    A class for visualizing Bézier curves and their control polygons
    """
    
    def __init__(self, figsize=(10, 8)):
        """
        Initialize the plotter with figure settings
        
        Args:
            figsize: Tuple specifying figure dimensions
        """
        self.figsize = figsize
        self.fig = None
        self.ax = None
    
    def plot_curve(self, x, y, cpoly, title=None, show_control_polygon=True):
        """
        Plot a Bézier curve with its control polygon
        
        Args:
            x: X-coordinates of the curve
            y: Y-coordinates of the curve
            cpoly: Control polygon (2×n array)
            title: Title for the plot
            show_control_polygon: Whether to show the control polygon
        """
        self.fig, self.ax = plt.subplots(figsize=self.figsize)
        
        if show_control_polygon:
            # Plot control polygon in green
            self.ax.plot(cpoly[0, :], cpoly[1, :], "g-", 
                        linewidth=2, label="Control Polygon", alpha=0.6)
            self.ax.plot(cpoly[0, :], cpoly[1, :], "go", markersize=8)
        
        # Plot Bézier curve in red
        self.ax.plot(x, y, "r-", linewidth=2, label="Bézier Curve")
        
        self.ax.set_xlabel("x")
        self.ax.set_ylabel("y")
        
        if title:
            self.ax.set_title(title)
        
        self.ax.legend()
        self.ax.grid(True, alpha=0.3)
        self.ax.axis("equal")
        
        return self.fig, self.ax
    
    def plot_subdivision_steps(self, cpoly, iterations_list):
        """
        Plot multiple subdivision iterations side by side
        
        Args:
            cpoly: Control polygon
            iterations_list: List of iteration counts to visualize
        """
        from ..algorithms.decasteljau import compute_bezier_curve
        
        num_plots = len(iterations_list)
        fig, axes = plt.subplots(1, num_plots, figsize=(5*num_plots, 5))
        
        if num_plots == 1:
            axes = [axes]
        
        for ax, n_iter in zip(axes, iterations_list):
            x, y = compute_bezier_curve(cpoly, n_iter)
            
            # Plot control polygon
            ax.plot(cpoly[0, :], cpoly[1, :], "g-", 
                   linewidth=1.5, label="Control Polygon", alpha=0.6)
            ax.plot(cpoly[0, :], cpoly[1, :], "go", markersize=6)
            
            # Plot curve
            ax.plot(x, y, "r-", linewidth=2, label="Bézier Curve")
            ax.plot(x, y, "b.", markersize=3, alpha=0.5)
            
            ax.set_title(f"Iterations: {n_iter}\n{len(x)} points")
            ax.set_xlabel("x")
            ax.set_ylabel("y")
            ax.legend(fontsize=8)
            ax.grid(True, alpha=0.3)
            ax.axis("equal")
        
        plt.tight_layout()
        return fig
    
    def show(self):
        """Display the plot"""
        plt.show()
    
    @staticmethod
    def save_figure(fig, filename, dpi=100):
        """
        Save figure to file
        
        Args:
            fig: Figure object to save
            filename: Output filename
            dpi: Resolution in dots per inch
        """
        fig.savefig(filename, dpi=dpi, bbox_inches='tight')
        print(f"Figure saved to {filename}")