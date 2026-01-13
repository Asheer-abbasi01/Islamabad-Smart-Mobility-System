import random

def hill_climbing_path(graph, start, goal, max_iterations=100):
    """
    Hill Climbing - local search algorithm.
    Finds a good (but not necessarily optimal) path.
    May get stuck in local optima.
    Returns: (path, cost, iterations)
    """
    if start not in graph or goal not in graph:
        return None, float('inf'), 0
    
    # Start with a random path (using DFS-like exploration)
    current_path = generate_random_path(graph, start, goal)
    if current_path is None:
        return None, float('inf'), 0
    
    current_cost = calculate_path_cost(graph, current_path)
    iterations = 0
    
    for i in range(max_iterations):
        iterations += 1
        
        # Generate neighbors by modifying current path
        neighbors = generate_neighbor_paths(graph, current_path, start, goal)
        
        if not neighbors:
            break
        
        # Find best neighbor
        best_neighbor = None
        best_cost = current_cost
        
        for neighbor_path in neighbors:
            neighbor_cost = calculate_path_cost(graph, neighbor_path)
            if neighbor_cost < best_cost:
                best_cost = neighbor_cost
                best_neighbor = neighbor_path
        
        # If no better neighbor, we're at local optimum
        if best_neighbor is None:
            break
        
        current_path = best_neighbor
        current_cost = best_cost
    
    return current_path, current_cost, iterations

def generate_random_path(graph, start, goal, max_attempts=50):
    """Generate a random valid path from start to goal using DFS."""
    for _ in range(max_attempts):
        stack = [(start, [start])]
        visited = set()
        
        while stack:
            node, path = stack.pop()
            
            if node == goal:
                return path
            
            if node in visited:
                continue
            
            visited.add(node)
            
            # Randomize neighbor order
            neighbors = [(n, w) for n, w in graph[node]]
            random.shuffle(neighbors)
            
            for neighbor, _ in neighbors:
                if neighbor not in visited:
                    stack.append((neighbor, path + [neighbor]))
    
    return None

def generate_neighbor_paths(graph, path, start, goal):
    """Generate neighbor paths by trying alternative routes at each node."""
    neighbors = []
    
    for i in range(len(path) - 1):
        current_node = path[i]
        next_node = path[i + 1]
        
        # Try alternative neighbors
        for neighbor, _ in graph[current_node]:
            if neighbor != next_node and neighbor not in path[:i+1]:
                # Create new path with this alternative
                new_path = path[:i+1] + [neighbor]
                
                # Try to complete path to goal
                completed = complete_path_to_goal(graph, neighbor, goal, set(new_path))
                if completed:
                    new_path.extend(completed)
                    neighbors.append(new_path)
    
    return neighbors

def complete_path_to_goal(graph, current, goal, visited):
    """Complete a path from current node to goal using BFS."""
    from collections import deque
    
    queue = deque([(current, [])])
    local_visited = visited.copy()
    
    while queue:
        node, path = queue.popleft()
        
        if node == goal:
            return path + [goal]
        
        if node in local_visited:
            continue
        
        local_visited.add(node)
        
        for neighbor, _ in graph[node]:
            if neighbor not in local_visited:
                queue.append((neighbor, path + [neighbor]))
    
    return None

def calculate_path_cost(graph, path):
    """Calculate total cost of a path."""
    if not path or len(path) < 2:
        return float('inf')
    
    cost = 0
    for i in range(len(path) - 1):
        u, v = path[i], path[i+1]
        found = False
        for neighbor, weight in graph[u]:
            if neighbor == v:
                cost += weight
                found = True
                break
        if not found:
            return float('inf')
    
    return cost
