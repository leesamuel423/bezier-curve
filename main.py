import numpy as np
import matplotlib.pyplot as plt


def subdecas(cpoly):
    """
    Takes a control polygon and returns two subdivided control polygons using
    de Casteljau algorithm at t=0.5

    Args:
        cpoly: 2×(m+1) matrix where m is the degree of the curve
               First row: x-coordinates, Second row: y-coordinates

    Returns:
        ud: Upper subdivision control polygon
        ld: Lower subdivision control polygon
    """
    m = cpoly.shape[1] - 1  # degree of the curve
    t = 0.5

    # Create storage for all intermediate points
    # We'll store b^j_i points in a structure
    b_points = {}

    # Initialize with original control points (b^0_i)
    for i in range(m + 1):
        b_points[(0, i)] = cpoly[:, i]

    # Compute intermediate points using de Casteljau algorithm
    for j in range(1, m + 1):
        for i in range(m - j + 1):
            # b^j_i = (1-t) * b^(j-1)_i + t * b^(j-1)_(i+1)
            b_points[(j, i)] = (1 - t) * b_points[(j - 1, i)] + t * b_points[
                (j - 1, i + 1)
            ]

    # Build ud and ld
    ud = np.zeros((2, m + 1))
    ld = np.zeros((2, m + 1))

    # ud = (b^0_0, b^1_0, b^2_0, ..., b^m_0)
    for j in range(m + 1):
        ud[:, j] = b_points[(j, 0)]

    # ld = (b^m_0, b^(m-1)_1, b^(m-2)_2, ..., b^0_m)
    for j in range(m + 1):
        ld[:, j] = b_points[(m - j, j)]

    return ud, ld


def subdivstep(lpoly):
    """
    Takes an array of control polygons and subdivides each one

    Args:
        lpoly: 2×(m+1)×l array of l control polygons

    Returns:
        lpoly2: 2×(m+1)×(2l) array with subdivided polygons
    """
    if len(lpoly.shape) == 2:
        # Single polygon case
        lpoly = lpoly[:, :, np.newaxis]
        l = 1
    else:
        l = lpoly.shape[2]

    m_plus_1 = lpoly.shape[1]
    lpoly2 = np.zeros((2, m_plus_1, 2 * l))

    for i in range(l):
        ud, ld = subdecas(lpoly[:, :, i])
        lpoly2[:, :, 2 * i] = ud
        lpoly2[:, :, 2 * i + 1] = ld

    return lpoly2


def itersubdiv(cpoly, n):
    """
    Iterates subdivision n times starting with input control polygon

    Args:
        cpoly: 2×(m+1) control polygon
        n: Number of subdivision iterations

    Returns:
        lpoly: 2×(m+1)×(2^n) array of control polygons
    """
    lpoly = cpoly[:, :, np.newaxis]  # Add third dimension

    for _ in range(n):
        lpoly = subdivstep(lpoly)

    return lpoly


def makelist(lpoly):
    """
    Concatenates control polygons removing duplicate first points

    Args:
        lpoly: 2×(m+1)×(2^n) array of control polygons

    Returns:
        lnodes: 2×(m×2^n+1) array of concatenated nodes
    """
    num_polys = lpoly.shape[2]
    m = lpoly.shape[1] - 1

    # Calculate total number of nodes
    total_nodes = m * num_polys + 1
    lnodes = np.zeros((2, total_nodes))

    # Add first polygon completely
    lnodes[:, : m + 1] = lpoly[:, :, 0]

    # Add remaining polygons without their first point
    current_pos = m + 1
    for i in range(1, num_polys):
        lnodes[:, current_pos : current_pos + m] = lpoly[:, 1:, i]
        current_pos += m

    return lnodes


def show_decas_subdiv2(cpoly, n):
    """
    Main function that performs de Casteljau subdivision

    Args:
        cpoly: 2×(m+1) control polygon
        n: Number of subdivision iterations

    Returns:
        x: Row vector of x-coordinates
        y: Row vector of y-coordinates
    """
    lpoly = itersubdiv(cpoly, n)
    lnodes = makelist(lpoly)
    x = lnodes[0, :]
    y = lnodes[1, :]
    return x, y


def run_decas_subdiv_g1(cpoly, M, flag=0):
    """
    Driver function to run subdivision and plot results

    Args:
        cpoly: Control polygon
        M: Number of subdivision iterations
        flag: Plotting flag (0 for plot, 1 for no plot)

    Returns:
        x, y: Coordinates of the subdivided curve
    """
    x, y = show_decas_subdiv2(cpoly, M)

    if flag == 0:
        plt.figure(figsize=(10, 8))

        # Plot control polygon in green
        plt.plot(cpoly[0, :], cpoly[1, :], "g-", linewidth=2, label="Control Polygon")
        plt.plot(cpoly[0, :], cpoly[1, :], "go", markersize=8)

        # Plot Bézier curve in red
        plt.plot(x, y, "r-", linewidth=2, label="Bézier Curve")

        plt.xlabel("x")
        plt.ylabel("y")
        plt.title(f"De Casteljau Subdivision (M={M})")
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.axis("equal")
        plt.show()

    return x, y


def run_decas_subdiv_g2(M, flag=0):
    """
    Driver function with interactive point selection

    Args:
        M: Number of subdivision iterations
        flag: Plotting flag (0 for plot, 1 for no plot)

    Returns:
        x, y: Coordinates of the subdivided curve
    """
    cpoly = getpoints()
    if cpoly is not None:
        return run_decas_subdiv_g1(cpoly, M, flag)
    else:
        print("No points selected")
        return None, None


def getpoints(n=None):
    """
    Interactive function to get control points by clicking

    Args:
        n: Number of points to get (None for unlimited until right-click)

    Returns:
        cpoly: 2×n control polygon
    """
    print("Click to add control points. Right-click or press Enter to finish.")

    fig, ax = plt.subplots(figsize=(10, 8))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title("Click to add control points")
    ax.grid(True, alpha=0.3)

    points = []
    line = None

    def onclick(event):
        nonlocal line
        if event.button == 1:  # Left click
            if n is None or len(points) < n:
                points.append([event.xdata, event.ydata])
                ax.plot(event.xdata, event.ydata, "go", markersize=8)

                # Update control polygon
                if len(points) > 1:
                    if line:
                        line.remove()
                    pts = np.array(points)
                    (line,) = ax.plot(pts[:, 0], pts[:, 1], "g-", linewidth=2)

                fig.canvas.draw()

                if n is not None and len(points) == n:
                    plt.close()
        elif event.button == 3:  # Right click
            plt.close()

    fig.canvas.mpl_connect("button_press_event", onclick)
    plt.show()

    if len(points) > 0:
        cpoly = np.array(points).T
        return cpoly
    else:
        return None


def verify_subdivision():
    """
    Verification function to test the algorithm with a simple example
    """
    print("\nVerification Test:")
    print("=" * 50)

    # Test with the example from the PDF: cpoly = [0 1 2 3; 0 4 5 0]
    cpoly = np.array([[0, 1, 2, 3], [0, 4, 5, 0]])
    print("Test control polygon:")
    print(f"x: {cpoly[0, :]}")
    print(f"y: {cpoly[1, :]}")

    # One iteration should give us specific points
    x, y = show_decas_subdiv2(cpoly, 1)
    print(f"\nAfter 1 iteration (should match PDF example):")
    print(f"x: {x}")
    print(f"y: {y}")
    print("Expected x: [0 0.5 1 1.5 2 2.5 3]")
    print("Expected y: [0 2 3.25 3.375 3.5 2.5 0]")

    # Verify the subdivision step
    ud, ld = subdecas(cpoly)
    print(f"\nSubdivision results:")
    print(f"ud (upper): x={ud[0, :]}, y={ud[1, :]}")
    print(f"ld (lower): x={ld[0, :]}, y={ld[1, :]}")

    # According to the PDF Figure 3:
    # After subdivision we should get the points shown in the figure
    print("\nIntermediate points from de Casteljau algorithm:")

    # Manual calculation for verification
    t = 0.5
    b0 = cpoly[:, 0]  # (0, 0)
    b1 = cpoly[:, 1]  # (1, 4)
    b2 = cpoly[:, 2]  # (2, 5)
    b3 = cpoly[:, 3]  # (3, 0)

    # First level
    b10 = (1 - t) * b0 + t * b1  # (0.5, 2)
    b11 = (1 - t) * b1 + t * b2  # (1.5, 4.5)
    b12 = (1 - t) * b2 + t * b3  # (2.5, 2.5)

    # Second level
    b20 = (1 - t) * b10 + t * b11  # (1, 3.25)
    b21 = (1 - t) * b11 + t * b12  # (2, 3.5)

    # Third level
    b30 = (1 - t) * b20 + t * b21  # (1.5, 3.375)

    print(f"b^1_0 = {b10} (should be (0.5, 2))")
    print(f"b^1_1 = {b11} (should be (1.5, 4.5))")
    print(f"b^1_2 = {b12} (should be (2.5, 2.5))")
    print(f"b^2_0 = {b20} (should be (1, 3.25))")
    print(f"b^2_1 = {b21} (should be (2, 3.5))")
    print(f"b^3_0 = {b30} (should be (1.5, 3.375))")


# Example usage and test cases
if __name__ == "__main__":
    # First run verification
    verify_subdivision()

    print("\n" + "=" * 50)
    print("Testing de Casteljau Subdivision Algorithm")
    print("=" * 50)

    # Part 1: Cubic curves
    test_cubic = [
        np.array([[0, 1, 2, 3], [0, 4, 5, 0]]),
        np.array([[0, 1, 3, 4], [-2, 2, -2, 0]]),
        np.array([[3, 0, 4, 1], [0, 3, 3, 0]]),
        np.array([[4, 0, 4, 0], [0, 1, 1, 0]]),
        np.array([[4, 0, 6, 2], [0, 6, 6, 0]]),
    ]

    print("\nPart 1: Cubic Bézier Curves")
    for i, cpoly in enumerate(test_cubic, 1):
        print(f"\nControl polygon {i}:")
        print(f"x: {cpoly[0, :]}")
        print(f"y: {cpoly[1, :]}")

        # Test with different M values
        for M in [1, 2, 6]:
            x, y = show_decas_subdiv2(cpoly, M)
            print(f"  M={M}: {len(x)} points generated")

    # Part 2: Higher degree curves
    test_higher = [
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

    print("\n" + "=" * 50)
    print("Part 2: Higher Degree Bézier Curves")
    for i, cpoly in enumerate(test_higher, 1):
        degree = cpoly.shape[1] - 1
        print(f"\nControl polygon {i} (degree {degree}):")
        print(f"x: {cpoly[0, :]}")
        print(f"y: {cpoly[1, :]}")

        # Test with M=6
        x, y = show_decas_subdiv2(cpoly, 6)
        print(f"  M=6: {len(x)} points generated")

    # Visualize one example
    print("\n" + "=" * 50)
    print("Visualizing example cubic curve...")
    cpoly_demo = np.array([[0, 1, 2, 3], [0, 4, 5, 0]])
    run_decas_subdiv_g1(cpoly_demo, 6, flag=0)
