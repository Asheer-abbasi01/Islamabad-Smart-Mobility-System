#!/usr/bin/env python3
"""
Test script for Islamabad Route Finder
Tests all algorithms with sample routes
"""

from utils.graph_loader import GraphLoader
from algorithms.bfs import bfs_path
from algorithms.dfs import dfs_path
from algorithms.ids import ids_path
from algorithms.ucs import ucs_path
from algorithms.dijkstra import dijkstra_path
from algorithms.astar import astar_path
from algorithms.hill_climbing import hill_climbing_path
from algorithms.genetic_algorithm import genetic_algorithm_route
from algorithms.csp import csp_route_simple

def test_all_algorithms():
    print("=" * 60)
    print("Testing Islamabad Route Finder")
    print("=" * 60)
    
    # Load graph
    loader = GraphLoader("graph_data.json")
    nodes, graph, edges = loader.load_graph()
    
    if not nodes:
        print("ERROR: Failed to load graph!")
        return
    
    print(f"[OK] Loaded {len(nodes)} nodes and {len(edges)} edges\n")
    
    # Test cases
    test_cases = [
        ("Blue Area", "PIMS"),
        ("F-6", "I-9"),
    ]
    
    for start, goal in test_cases:
        print(f"\n{'='*60}")
        print(f"Route: {start} -> {goal}")
        print(f"{'='*60}")
        
        # BFS
        path, cost, visited = bfs_path(graph, start, goal)
        print(f"BFS:          {' -> '.join(path) if path else 'No path'}")
        print(f"              Cost: {cost:.2f} km, Visited: {visited} nodes")
        
        # DFS
        path, cost, visited = dfs_path(graph, start, goal)
        print(f"DFS:          {' -> '.join(path) if path else 'No path'}")
        print(f"              Cost: {cost:.2f} km, Visited: {visited} nodes")
        
        # IDS
        path, cost, visited = ids_path(graph, start, goal)
        print(f"IDS:          {' -> '.join(path) if path else 'No path'}")
        print(f"              Cost: {cost:.2f} km, Visited: {visited} nodes")
        
        # UCS
        path, cost, visited = ucs_path(graph, start, goal)
        print(f"UCS:          {' -> '.join(path) if path else 'No path'}")
        print(f"              Cost: {cost:.2f} km, Visited: {visited} nodes")
        
        # Dijkstra
        path, cost, visited = dijkstra_path(graph, start, goal)
        print(f"Dijkstra:     {' -> '.join(path) if path else 'No path'}")
        print(f"              Cost: {cost:.2f} km, Visited: {visited} nodes")
        
        # A*
        path, cost, visited = astar_path(graph, start, goal, nodes)
        print(f"A*:           {' -> '.join(path) if path else 'No path'}")
        print(f"              Cost: {cost:.2f} km, Visited: {visited} nodes")
        
        # Hill Climbing
        path, cost, iterations = hill_climbing_path(graph, start, goal)
        print(f"Hill Climb:   {' -> '.join(path) if path else 'No path'}")
        print(f"              Cost: {cost:.2f} km, Iterations: {iterations}")
    
    # Genetic Algorithm
    print(f"\n{'='*60}")
    print("Genetic Algorithm (Multi-Stop)")
    print(f"{'='*60}")
    cities = ["Blue Area", "F-10", "G-9", "I-8"]
    best_route, cost, gen = genetic_algorithm_route(graph, nodes, cities)
    print(f"Cities: {', '.join(cities)}")
    print(f"Best route: {' -> '.join(best_route)}")
    print(f"Cost: {cost:.2f} km, Found at generation: {gen}")
    
    # CSP
    print(f"\n{'='*60}")
    print("CSP (Constraint Satisfaction)")
    print(f"{'='*60}")
    avoid = ["Zero Point"]
    path, cost, checked = csp_route_simple(graph, "Blue Area", "F-6", avoid)
    print(f"Route avoiding {avoid}: {' -> '.join(path) if path else 'No path'}")
    print(f"Cost: {cost:.2f} km, Nodes checked: {checked}")
    
    print(f"\n{'='*60}")
    print("All tests completed successfully! [OK]")
    print(f"{'='*60}\n")

if __name__ == "__main__":
    test_all_algorithms()
