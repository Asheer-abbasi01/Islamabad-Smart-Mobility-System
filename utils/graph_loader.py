import json
from collections import defaultdict

class GraphLoader:
    def __init__(self, file_path):
        self.file_path = file_path
        self.nodes = {}
        self.adjacency_list = defaultdict(list)
        self.edges = []

    def load_graph(self):
        try:
            with open(self.file_path, 'r') as f:
                data = json.load(f)
                self.nodes = data.get("nodes", {})
                raw_edges = data.get("edges", [])
                
                for edge in raw_edges:
                    u, v, w = edge["u"], edge["v"], edge["weight"]
                    self.adjacency_list[u].append((v, w))
                    self.adjacency_list[v].append((u, w)) # Undirected graph
                    self.edges.append((u, v, w))
                    
            return self.nodes, self.adjacency_list, self.edges
        except FileNotFoundError:
            print(f"Error: File {self.file_path} not found.")
            return {}, defaultdict(list), []
        except json.JSONDecodeError:
            print(f"Error: Invalid JSON format in {self.file_path}.")
            return {}, defaultdict(list), []
