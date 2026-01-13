def csp_route_with_constraints(graph, start, goal, constraints):
    """
    Constraint Satisfaction Problem solver for route planning.
    Finds a path that satisfies given constraints.
    
    Args:
        graph: adjacency list
        start: starting node
        goal: destination node
        constraints: dictionary with constraint types:
            - 'forbidden_nodes': list of nodes to avoid
            - 'required_nodes': list of nodes that must be visited
            - 'max_cost': maximum allowed total cost
            - 'time_restrictions': dict of {node: (start_time, end_time)} for time-based restrictions
    
    Returns: (path, cost, nodes_checked)
    """
    if start not in graph or goal not in graph:
        return None, float('inf'), 0
    
    forbidden = set(constraints.get('forbidden_nodes', []))
    required = set(constraints.get('required_nodes', []))
    max_cost = constraints.get('max_cost', float('inf'))
    
    # Use backtracking search
    result = backtrack_search(graph, start, goal, forbidden, required, max_cost, [], {start}, 0, 0)
    
    if result:
        return result
    else:
        return None, float('inf'), 0

def backtrack_search(graph, current, goal, forbidden, required, max_cost, path, visited, current_cost, nodes_checked):
    """
    Backtracking search with constraint checking.
    """
    path = path + [current]
    nodes_checked += 1
    
    # Check if we've exceeded max cost
    if current_cost > max_cost:
        return None
    
    # Check if we reached goal
    if current == goal:
        # Verify all required nodes are visited
        if required.issubset(set(path)):
            return (path, current_cost, nodes_checked)
        else:
            return None
    
    # Try each neighbor
    for neighbor, weight in graph.get(current, []):
        # Skip if forbidden
        if neighbor in forbidden:
            continue
        
        # Skip if already visited (avoid cycles)
        if neighbor in visited:
            continue
        
        # Skip if cost would exceed maximum
        if current_cost + weight > max_cost:
            continue
        
        # Recursively search
        new_visited = visited.copy()
        new_visited.add(neighbor)
        
        result = backtrack_search(
            graph, neighbor, goal, forbidden, required, max_cost,
            path, new_visited, current_cost + weight, nodes_checked
        )
        
        if result:
            return result
    
    return None

def csp_route_simple(graph, start, goal, avoid_nodes=None):
    """
    Simplified CSP: Find route avoiding certain nodes.
    
    Args:
        graph: adjacency list
        start: starting node
        goal: destination node
        avoid_nodes: list of nodes to avoid (e.g., traffic zones)
    
    Returns: (path, cost, nodes_checked)
    """
    if avoid_nodes is None:
        avoid_nodes = []
    
    constraints = {
        'forbidden_nodes': avoid_nodes,
        'required_nodes': [],
        'max_cost': float('inf')
    }
    
    return csp_route_with_constraints(graph, start, goal, constraints)

def csp_route_with_required_stops(graph, start, goal, must_visit):
    """
    CSP: Find route that must pass through certain nodes.
    
    Args:
        graph: adjacency list
        start: starting node
        goal: destination node
        must_visit: list of nodes that must be visited
    
    Returns: (path, cost, nodes_checked)
    """
    constraints = {
        'forbidden_nodes': [],
        'required_nodes': must_visit,
        'max_cost': float('inf')
    }
    
    return csp_route_with_constraints(graph, start, goal, constraints)

def csp_route_with_budget(graph, start, goal, max_distance):
    """
    CSP: Find route within distance budget.
    
    Args:
        graph: adjacency list
        start: starting node
        goal: destination node
        max_distance: maximum allowed distance
    
    Returns: (path, cost, nodes_checked)
    """
    constraints = {
        'forbidden_nodes': [],
        'required_nodes': [],
        'max_cost': max_distance
    }
    
    return csp_route_with_constraints(graph, start, goal, constraints)
