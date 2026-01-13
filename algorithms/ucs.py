import heapq

def ucs_path(graph, start, goal):
    """
    Uniform Cost Search - finds optimal weighted path.
    Equivalent to Dijkstra's algorithm but framed as UCS (from AI Lab).
    Returns: (path, cost, visited_count)
    """
    if start not in graph or goal not in graph:
        return None, float('inf'), 0

    # Priority queue stores (cost, current_node, path)
    pq = [(0, start, [start])]
    visited = set()
    visited_count = 0
    
    min_costs = {node: float('inf') for node in graph}
    min_costs[start] = 0
    
    while pq:
        current_cost, current_node, path = heapq.heappop(pq)
        
        if current_node in visited:
            continue
        
        visited.add(current_node)
        visited_count += 1
        
        if current_node == goal:
            return path, current_cost, visited_count
        
        for neighbor, weight in graph[current_node]:
            if neighbor in visited:
                continue
                
            new_cost = current_cost + weight
            
            if new_cost < min_costs[neighbor]:
                min_costs[neighbor] = new_cost
                heapq.heappush(pq, (new_cost, neighbor, path + [neighbor]))
                
    return None, float('inf'), visited_count
