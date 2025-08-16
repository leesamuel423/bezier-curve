import numpy as np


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


def compute_bezier_curve(cpoly, n):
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


def evaluate_bezier_point(cpoly, t):
    """
    Evaluate a single point on the Bézier curve at parameter t

    Args:
        cpoly: 2×(m+1) control polygon
        t: Parameter value (0 <= t <= 1)

    Returns:
        point: 2D point on the curve
    """
    m = cpoly.shape[1] - 1  # degree of the curve

    # Create storage for intermediate points
    b_points = {}

    # Initialize with original control points
    for i in range(m + 1):
        b_points[(0, i)] = cpoly[:, i]

    # Compute intermediate points using de Casteljau algorithm
    for j in range(1, m + 1):
        for i in range(m - j + 1):
            b_points[(j, i)] = (1 - t) * b_points[(j - 1, i)] + t * b_points[
                (j - 1, i + 1)
            ]

    return b_points[(m, 0)]

