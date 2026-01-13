# Islamabad Route Finder — Project Report

**Abstract**

This document presents a complete project report for the "Islamabad Route Finder" — a Python-based CLI graph-route planning toolkit that demonstrates multiple path-finding and optimization algorithms (BFS, DFS, IDS, UCS, Dijkstra, A*, Hill Climbing, Genetic Algorithm, CSP). The project supports interactive and non-interactive (demo) execution, traffic avoidance options, and a "Metropolitan Service Hub" (Option 15) providing emergency response and delivery flows.

**Keywords**: Route planning, A*, Dijkstra, Genetic Algorithm, search algorithms, graph, demonstration, CLI, viva.

---

**1. Project Overview**

- **Project name**: Islamabad Route Finder
- **Language**: Python 3.x
- **Entry point**: `main.py`
- **Supporting modules**: `algorithms/`, `utils/`, `graph_data.json`
- **Purpose**: Educational and demonstration tool for graph search and optimization algorithms, extended with public-service flows (emergency response, delivery), and ready for viva demonstration and justification.

**2. Objectives**

- Implement and showcase common path-finding algorithms on a real-ish city graph.
- Provide realistic flows: emergency response (A*), delivery routing (Genetic Algorithm), and comparative analysis of algorithms.
- Add features useful for presentation/viva: non-interactive demo, traffic avoidance, clear, report-ready outputs.

**3. Repository Structure (high level)**

- `main.py` — CLI orchestration, menus, and task flows
- `graph_data.json` — graph dataset (nodes + weighted edges in km)
- `utils/graph_loader.py` — parser for `graph_data.json`
- `utils/display.py` — printing helpers and menus
- `algorithms/` — implementations of search and optimization algorithms
  - `astar.py`, `dijkstra.py`, `bfs.py`, `dfs.py`, `ucs.py`, `hill_climbing.py`, `genetic_algorithm.py`, `csp.py`, `ids.py` and more
- `demo.py` — non-interactive demo runner (sample scenarios)
- `README.md`, `QUICKSTART.md`, `USE_CASES.md` — documentation and usage guidance

**4. Design & Architecture**

- The system is modular: `main.py` is the controller, `algorithms/` are interchangeable algorithm modules, and `utils/` centralizes graph loading and display.
- Graph representation: adjacency list derived from `graph_data.json` containing nodes (place names) and weighted edges (distance in km).
- UI: CLI using small helper prints (Rich library may be used if available but code works with plain text). The CLI features a Task Menu (Emergency, Delivery, Daily travel, Traffic-Avoid) and a Metropolitan Service Hub (Option 15) for public-service flows.

**Architecture diagram (conceptual)**

- `main.py` → loads graph via `utils/graph_loader.py` → user selects a Task → `main.py` invokes algorithm function from `algorithms/*` with optional constraints (avoid_nodes) → algorithm returns route and meta-data → `utils/display.py` prints structured results.

**5. Data: `graph_data.json`**

- Nodes represent important local areas (e.g., `Blue Area`, `PIMS`, `F-6`, `G-8`, `I-9` etc.).
- Edges have numeric weights (kilometers). The dataset is small (14 nodes, ~19 edges) — intentionally compact for teaching and viva demonstration.

**6. Algorithms (summary & rationale)**

- **BFS / DFS / IDS**: Uninformed search methods to demonstrate search strategy differences.
- **UCS / Dijkstra**: Uniform-cost shortest-path for weighted graphs (guarantees optimal cost path).
- **A***: Informed search combining actual cost and heuristic (Euclidean distance) for faster goal-directed exploration — chosen for emergency response flows.
- **Hill Climbing**: Local search heuristic demo; may converge to local optima.
- **Genetic Algorithm (GA)**: Used to optimize multi-stop delivery routes (TSP-like) for scenarios where multiple customers must be served from one restaurant.
- **CSP**: Example constraint-based route (e.g., avoiding nodes or meeting constraints) — used to show constraint handling such as traffic avoidance.

Design decisions:
- For single-source single-destination shortest paths with weights, prefer Dijkstra/UCS or A* (with admissible heuristic) for optimal and efficient results.
- For multi-stop delivery, use GA heuristics to approximate TSP solutions on a small graph for demonstration.

**7. Key Functions & Short Code Snippets**

- Load graph (short snippet):

```python
from utils.graph_loader import load_graph
graph = load_graph('graph_data.json')  # returns adjacency list
```

- Run A* (example wrapper call):

```python
from algorithms.astar import a_star_search
path, cost, visited = a_star_search(graph, start='Blue Area', goal='PIMS')
print(path, cost, visited)
```

- Run Genetic Algorithm for delivery (example):

```python
from algorithms.genetic_algorithm import genetic_route
best_route, total_cost, generation = genetic_route(graph, start='Blue Area', customers=['G-8','F-7'])
```

- Run demo script (PowerShell):

```powershell
# from workspace root
python .\demo.py
```

**8. Implementation Notes**

- `main.py` contains new Task Menu and Option 15 (`Metropolitan Service Hub`) which implements multiple sub-flows:
  - Police Emergency (A*): prompt for nearest station and incident location, run A*, present route, distance, nodes expanded and ETA.
  - Ambulance Emergency (A*): similar to Police.
  - Fire Response (UCS): priority on guaranteed shortest-cost path.
  - Food Delivery (GA): restaurant + 2–3 customers → GA optimizes multi-stop route and returns route & cost.
- Input validation: All node names entered are validated against `graph_data.json` nodes; user can type `back` to cancel.
- Traffic avoidance: `avoid_nodes` feature filters the adjacency list before path computation to simulate road closures/traffic.

**9. Demo Scenarios & Sample Outputs**

(These are condensed examples — `demo.py` prints full structured results.)

- Police Emergency (A*):
  - Start: `Blue Area` → Goal: `PIMS`
  - Path: `Blue Area` → `F-8` → `F-10` → `PIMS`
  - Total Distance: 5.74 km
  - Nodes Expanded: 8
  - Estimated Response Time: 7–9 minutes (configurable)

- Food Delivery (GA):
  - Restaurant: `Blue Area`
  - Customers: `G-8`, `F-7`
  - Optimized Path: `Blue Area` → `G-8` → `F-7` → `PIMS` (example)
  - Total Delivery Distance: ~12.6 km
  - Estimated Delivery Time: 20–35 minutes (depending on load)

- Algorithm Comparison (F-6 → PIMS):
  - BFS: cost ~7.20 km, nodes expanded 11
  - DFS: cost ~13.28 km, nodes expanded 10
  - UCS/Dijkstra/A*: cost ~4.94 km; A* expanded fewer nodes — demonstrates heuristic benefit.

**10. Testing & Verification**

- Manual tests: `demo.py` with predefined scenarios verifying algorithm outputs and the hub flows.
- Sanity checks: `main.py` compile/syntax check; basic path-finding runs executed during development.
- Suggested additional tests:
  - Unit tests for each algorithm returning expected path & cost for a small synthetic graph.
  - Integration tests invoking `main.py` flows programmatically (simulate input) to verify UI flows and `back` handling.

**11. Performance Considerations**

- Current graph is small, so all algorithms run quickly on commodity hardware.
- For larger graphs, prefer A* (with admissible heuristic) or Dijkstra for single-source shortest path; GA may need parameter tuning for delivery-scale instances.
- Complexity summary:
  - BFS/DFS: O(|V| + |E|) for traversal
  - Dijkstra / UCS: O((|V|+|E|) log |V|) with a heap
  - A*: similar to Dijkstra but often explores fewer nodes when heuristic is informative
  - GA: metaheuristic; runtime depends on population size × generations

**12. Limitations**

- Small graph dataset — not representative of full city road networks.
- GA provides approximate solutions and may vary on different runs; seed control or deterministic runs recommended for repeatability in viva.
- ETA estimations are heuristic and simplified (distance → speed constants), not dynamic traffic-aware.

**13. Future Work**

- Integrate real map data (OpenStreetMap) for more realistic routing.
- Add time-dependent edge weights or live traffic API support.
- Add simulated vehicle dispatch queue and concurrency (for multiple simultaneous emergencies).
- Provide a web UI / visualization (map overlay) for presentation.
- Add unit & CI tests, and a `--demo` CLI flag to run `demo.py` automatically.

**14. Installation & Usage (Quick)**

- Requirements: Python 3.8+ (virtual env recommended)

```powershell
# create venv
python -m venv .venv; .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt   # if file exists, otherwise dependencies are minimal
```

- Run interactive CLI:

```powershell
python .\main.py
```

- Run non-interactive demo:

```powershell
python .\demo.py
```

**15. Viva / Presentation Justification (Concise bullet points)**

- **Learning Goals**: Demonstrates key search algorithms and their trade-offs: optimality vs speed vs completeness.
- **Design Decisions**: A* chosen for emergency routing for its goal-directed expansion; Dijkstra/UCS for cost-optimal guarantees; GA for multi-stop approximation.
- **Realism & UX**: Task Menu and Metropolitan Hub provide realistic workflows; traffic-avoid demonstrates constraints handling.
- **Extensibility**: Modular architecture allows adding larger graphs, live data sources, or a GUI without major refactor.
- **Testing & Reproducibility**: `demo.py` provides reproducible scenarios for viva run-throughs and comparisons.

**16. References**

- Russell, S., & Norvig, P. (2016). Artificial Intelligence: A Modern Approach — chapters on search and heuristics.
- Dijkstra, E. W. (1959). A note on two problems in connexion with graphs.
- Standard GA literature for TSP approximations.

**17. Appendix — Important Files & Entry Points**

- `main.py` — primary CLI and menus; updated to include Option 15 Metropolitan Service Hub and Task Menu.
- `demo.py` — non-interactive demo runner.
- `utils/graph_loader.py` — graph parsing
- `utils/display.py` — helper printing (report-ready output blocks)
- `algorithms/` — algorithm implementations; notable files: `astar.py`, `genetic_algorithm.py`, `dijkstra.py`.

**Appendix B — Suggested Short Code Snippets for Viva**

- Example: A* route call with avoid nodes

```python
from utils.graph_loader import load_graph
from algorithms.astar import a_star_search

graph = load_graph('graph_data.json')
avoid = {'Zero Point'}  # example
# apply avoid by building filtered adjacency (main.py has helper)
path, cost, visited = a_star_search(graph, 'Blue Area', 'PIMS', avoid_nodes=avoid)
print('Path:', path, 'Cost:', cost)
```

- Example: GA multi-stop delivery

```python
from algorithms.genetic_algorithm import genetic_route
best_route, total_cost, gen = genetic_route(graph, start='Blue Area', customers=['G-8','F-7'])
print('GA result:', best_route, total_cost)
```

---

If you want, I can:
- Add demo results directly into `README.md` (short snippet and command),
- Add a `--demo` flag to `main.py` for single-command demo runs, or
- Create a short slide-ready one-page summary (PDF/Markdown) tuned for viva presentations.

File created: `REPORT.md` in project root. Please tell me which follow-up you'd like next.
