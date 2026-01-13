import math

def euclidean_distance(node_a_coords, node_b_coords):
    """
    Calculates the Euclidean distance between two points (x, y).
    """
    x1, y1 = node_a_coords["x"], node_a_coords["y"]
    x2, y2 = node_b_coords["x"], node_b_coords["y"]
    return math.sqrt((x1 - x2)**2 + (y1 - y2)**2)