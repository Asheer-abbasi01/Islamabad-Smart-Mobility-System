import random

def genetic_algorithm_route(graph, nodes_coords, cities_to_visit, population_size=50, generations=100, mutation_rate=0.2):
    """
    Genetic Algorithm for finding optimal order to visit multiple cities (TSP variant).
    
    Args:
        graph: adjacency list
        nodes_coords: dictionary of node coordinates
        cities_to_visit: list of city names to visit in optimal order
        population_size: number of routes in populatio
        generations: number of evolution iterations
        mutation_rate: probability of mutation
    
    Returns: (best_route, total_cost, generation_found)
    """
    if len(cities_to_visit) < 2:
        return cities_to_visit, 0, 0
    
    # Initialize population with random permutations
    population = []
    for _ in range(population_size):
        route = cities_to_visit.copy()
        random.shuffle(route)
        population.append(route)
    
    best_ever_route = None
    best_ever_cost = float('inf')
    generation_found = 0
    
    for gen in range(generations):
        # Evaluate fitness
        fitness_scores = []
        for route in population:
            cost = calculate_route_cost(graph, route)
            fitness = 1.0 / (1.0 + cost)  # Lower cost = higher fitness
            fitness_scores.append((route, cost, fitness))
        
        # Sort by fitness (best first)
        fitness_scores.sort(key=lambda x: x[2], reverse=True)
        
        # Track best solution
        if fitness_scores[0][1] < best_ever_cost:
            best_ever_cost = fitness_scores[0][1]
            best_ever_route = fitness_scores[0][0].copy()
            generation_found = gen
        
        # Selection: keep top 20%
        elite_count = max(2, population_size // 5)
        new_population = [route for route, _, _ in fitness_scores[:elite_count]]
        
        # Crossover and mutation to fill rest of population
        while len(new_population) < population_size:
            # Tournament selection
            parent1 = tournament_selection(fitness_scores, k=3)
            parent2 = tournament_selection(fitness_scores, k=3)
            
            # Crossover
            child = order_crossover(parent1, parent2)
            
            # Mutation
            if random.random() < mutation_rate:
                child = swap_mutation(child)
            
            new_population.append(child)
        
        population = new_population
    
    return best_ever_route, best_ever_cost, generation_found

def calculate_route_cost(graph, route):
    """Calculate total distance for visiting cities in given order."""
    if len(route) < 2:
        return 0
    
    total_cost = 0
    for i in range(len(route) - 1):
        # Find shortest path between consecutive cities using BFS/UCS
        cost = get_distance_between_nodes(graph, route[i], route[i+1])
        if cost == float('inf'):
            return float('inf')
        total_cost += cost
    
    return total_cost

def get_distance_between_nodes(graph, start, end):
    """Get shortest distance between two nodes using simple BFS."""
    if start == end:
        return 0
    
    from collections import deque
    queue = deque([(start, 0)])
    visited = {start}
    
    while queue:
        node, cost = queue.popleft()
        
        for neighbor, weight in graph.get(node, []):
            if neighbor == end:
                return cost + weight
            
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, cost + weight))
    
    return float('inf')

def tournament_selection(fitness_scores, k=3):
    """Select best route from k random candidates."""
    candidates = random.sample(fitness_scores, min(k, len(fitness_scores)))
    best = max(candidates, key=lambda x: x[2])
    return best[0]

def order_crossover(parent1, parent2):
    """Order crossover (OX) - preserves relative order."""
    size = len(parent1)
    if size <= 2:
        return parent1.copy()
    
    # Select random segment from parent1
    start, end = sorted(random.sample(range(size), 2))
    
    # Copy segment from parent1
    child = [None] * size
    child[start:end+1] = parent1[start:end+1]
    
    # Fill remaining positions with parent2's order
    parent2_filtered = [city for city in parent2 if city not in child]
    
    idx = 0
    for i in range(size):
        if child[i] is None:
            child[i] = parent2_filtered[idx]
            idx += 1
    
    return child

def swap_mutation(route):
    """Swap two random cities in route."""
    if len(route) < 2:
        return route
    
    route = route.copy()
    i, j = random.sample(range(len(route)), 2)
    route[i], route[j] = route[j], route[i]
    return route