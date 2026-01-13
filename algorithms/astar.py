import heapq
from utils.heuristics import euclidean_distance

def astar_path(graph, start, goal, nodes_coords):
    """
    Finds the shortest path using A* algorithm with Euclidean distance heuristic.
    Returns: (path, cost, visited_count)
    """
    if start not in graph or goal not in graph:
        return None, float('inf'), 0

    # Priority queue stores (f_score, g_score, current_node, path)
    # f_score = g_score + h_score
    start_h = euclidean_distance(nodes_coords[start], nodes_coords[goal])
    pq = [(start_h, 0, start, [start])]
    
    visited = set()
    visited_count = 0
    
    g_scores = {node: float('inf') for node in graph}
    g_scores[start] = 0
    
    while pq:
        f, current_g, current_node, path = heapq.heappop(pq)
        
        if current_node in visited:
            continue
            
        visited.add(current_node)
        visited_count += 1
        
        if current_node == goal:
            return path, current_g, visited_count
        
        for neighbor, weight in graph[current_node]:
            new_g = current_g + weight
            
            if new_g < g_scores[neighbor]:
                g_scores[neighbor] = new_g
                h = euclidean_distance(nodes_coords[neighbor], nodes_coords[goal])
                f_new = new_g + h
                heapq.heappush(pq, (f_new, new_g, neighbor, path + [neighbor]))
                
    return None, float('inf'), visited_count
