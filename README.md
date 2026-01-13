# Islamabad Smart Mobility System

A clean and simple route planning system for Islamabad using graph algorithms with a user-friendly colored terminal interface.

## Features

1. **Emergency Route** 🚨 - Fast ambulance/police routing using A* algorithm
2. **Daily Commute** 🚗 - Optimal route for daily travel
3. **Delivery Route** 📦 - Multi-stop optimization using Genetic Algorithm
4. **Road Block Reporting** ⚠️ - Report blocked roads and automatically reroute
5. **Algorithm Lab** 🔬 - Manually test different algorithms
6. **Simulation Mode** 🎬 - Run predefined scenarios

## Installation

1. Install Python 3.7+
2. Install required package:
```bash
pip install colorama
```

That's it! No other dependencies needed.

## Usage

```bash
python main.py
```

Follow the on-screen colored menu to select features.

## Features Overview

### Color-Coded Interface
- 🔴 **Red** - Emergency routes and errors
- 🔵 **Blue** - Daily commute
- 🟢 **Green** - Delivery and success messages
- 🟡 **Yellow** - Warnings and road blocks
- 🟣 **Magenta** - Algorithm lab
- 🔷 **Cyan** - Simulation and info

### Algorithms Available

- **A*** - Optimal path with heuristic (fastest for emergency)
- **Dijkstra** - Optimal path without heuristic
- **BFS** - Shortest path by hops (unweighted)
- **DFS** - Deep exploration
- **IDS** - Iterative deepening search
- **UCS** - Uniform cost search
- **Hill Climbing** - Local optimization
- **Genetic Algorithm** - Multi-stop delivery optimization

## Graph Data

The system uses 14 Islamabad locations:
- Blue Area, Zero Point
- F-6, F-7, F-8, F-10
- G-6, G-7, G-8, G-9
- I-8, I-9
- PIMS (hospital)
- Margalla

19 edges connect these locations with real distances in kilometers.

## Example Usage

### Emergency Route
```
Select option: 1
Start location: Blue Area
Destination: PIMS

Algorithm: A* (Emergency Priority)
Route: Blue Area → Zero Point → F-7 → F-10 → PIMS
Distance: 5.74 km
Estimated Time: 9 minutes
```

### Delivery Route
```
Select option: 3
Restaurant location: F-8
Stops: G-7, I-9, Margalla

Optimized Route: F-8 → I-9 → G-7 → Margalla
Total Distance: 20.35 km
```

## File Structure

```
IslamabadRouteFinder/
├── main.py                 # Main application (colored UI)
├── graph_data.json         # City map data
├── algorithms/             # Algorithm implementations
│   ├── astar.py
│   ├── bfs.py
│   ├── dfs.py
│   ├── dijkstra.py
│   ├── ucs.py
│   ├── ids.py
│   ├── hill_climbing.py
│   ├── genetic_algorithm.py
│   └── csp.py
├── utils/                  # Utility functions
│   ├── graph_loader.py
│   ├── display.py
│   └── heuristics.py
└── scenarios/              # Simulation scenarios
    └── emergency_response.json
```

## Code Quality

- ✅ Clean, readable Python code
- ✅ Proper comments and documentation
- ✅ Simple error handling
- ✅ User-friendly colored output
- ✅ Cross-platform compatible (colorama)

## Notes

- Colors work on Windows, Mac, and Linux
- If colorama is not installed, the program will still work without colors
- Simple and professional interface
- Educational project for AI Lab

## License

Educational project for AI Lab - Route Planning & Graph Algorithms