from collections import deque

def bfs_path(graph, start, goal):
    """
    Finds the shortest path in terms of number of hops using BFS.
    Returns: (path, cost, visited_count)
    """
    if start not in graph or goal not in graph:
        return None, float('inf'), 0
    
    queue = deque([(start, [start])])
    visited = {start}
    visited_count = 0
    
    while queue:
        current_node, path = queue.popleft()
        visited_count += 1
        
        if current_node == goal:
            # Calculate total weight for the found path
            total_cost = 0
            for i in range(len(path) - 1):
                u, v = path[i], path[i+1]
                # Find weight in adjacency list
                for neighbor, weight in graph[u]:
                    if neighbor == v:
                        total_cost += weight
                        break
            return path, total_cost, visited_count
        
        for neighbor, weight in graph[current_node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))
                
    return None, float('inf'), visited_count