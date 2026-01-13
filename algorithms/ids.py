from collections import deque

def ids_path(graph, start, goal, max_depth=15):
    """
    Iterative Deepening Search - combines benefits of BFS and DFS.
    Guarantees optimal solution (in terms of hops) with DFS memory efficiency.
    Returns: (path, cost, visited_count)
    """
    if start not in graph or goal not in graph:
        return None, float('inf'), 0
    
    total_visited = 0
    
    # Try increasing depths
    for depth_limit in range(max_depth + 1):
        result, visited = depth_limited_search(graph, start, goal, depth_limit)
        total_visited += visited
        
        if result is not None:
            # Calculate cost
            path = result
            cost = 0
            for i in range(len(path) - 1):
                u, v = path[i], path[i+1]
                for neighbor, weight in graph[u]:
                    if neighbor == v:
                        cost += weight
                        break
            return path, cost, total_visited
    
    return None, float('inf'), total_visited

def depth_limited_search(graph, start, goal, limit):
    """
    DFS with depth limit.
    Returns: (path, visited_count)
    """
    visited_count = 0
    stack = [(start, [start], 0)]  # (node, path, depth)
    visited = set()
    
    while stack:
        node, path, depth = stack.pop()
        
        if node in visited:
            continue
            
        visited.add(node)
        visited_count += 1
        
        if node == goal:
            return path, visited_count
        
        if depth < limit:
            for neighbor, weight in reversed(graph[node]):
                if neighbor not in visited:
                    stack.append((neighbor, path + [neighbor], depth + 1))
    
    return None, visited_count
