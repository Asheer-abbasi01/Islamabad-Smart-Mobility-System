def dfs_path(graph, start, goal):
    """
    Finds a path using DFS.
    Returns: (path, cost, visited_count)
    """
    if start not in graph or goal not in graph:
        return None, float('inf'), 0

    stack = [(start, [start], 0)] # (node, path, current_cost)
    visited = set()
    visited_count = 0
    
    while stack:
        current_node, path, current_cost = stack.pop()
        
        if current_node in visited:
            continue
            
        visited.add(current_node)
        visited_count += 1
        
        if current_node == goal:
            return path, current_cost, visited_count
        
        # Add neighbors to stack
        # Reverse to visit in a somewhat predictable order if needed, but not strictly necessary for standard DFS
        for neighbor, weight in reversed(graph[current_node]):
            if neighbor not in visited:
                stack.append((neighbor, path + [neighbor], current_cost + weight))
                
    return None, float('inf'), visited_count
