# Quick Start Guide - Islamabad Route Finder

## Installation (2 minutes)

```bash
# 1. Navigate to project folder
cd d:/AI-Lab/Project/IslamabadRouteFinder

# 2. Install dependencies
pip install rich

# 3. Run the application
python main.py
```

## First Time Usage

When you run `python main.py`, you'll see:

```
╭─────────────────────────────────────────╮
│     Islamabad Route Finder              │
│   Smart City Navigation System          │
╰─────────────────────────────────────────╯

[OK] Loaded 14 nodes and 19 edges
```

## Quick Examples

### Example 1: Find Fastest Route (Recommended for beginners)

```
Enter your choice: 6
Enter start node: Blue Area
Enter goal node: PIMS

Result: Blue Area -> F-8 -> F-10 -> PIMS
Distance: 5.74 km
```

### Example 2: Avoid Traffic Zone

```
Enter your choice: 9
Enter start node: Blue Area
Enter goal node: F-6
Choose constraint type: 1
Nodes to avoid: Zero Point

Result: Alternative route avoiding Zero Point
```

### Example 3: Multi-Stop Delivery

```
Enter your choice: 8
Cities: Blue Area, F-10, G-9, I-8

Result: Optimized visiting order
Total distance calculated
```

## Available Nodes

- Blue Area
- Zero Point
- F-6, F-7, F-8, F-10
- G-6, G-7, G-8, G-9
- I-8, I-9
- PIMS
- Margalla

## Menu Options Explained

| Option | Algorithm | When to Use |
|--------|-----------|-------------|
| 1 | BFS | Minimum stops |
| 2 | DFS | Explore paths |
| 3 | IDS | Memory efficient |
| 4 | UCS | Optimal distance |
| 5 | Dijkstra | Optimal distance |
| 6 | A* | **Fastest optimal** ⭐ |
| 7 | Hill Climbing | Quick approximation |
| 8 | Genetic Algorithm | Multi-stop routes |
| 9 | CSP | With constraints |
| 10 | Compare All | See all results |
| 11 | View Graph | See map data |

## Tips

✅ **For most users**: Use option 6 (A*) - fastest and optimal
✅ **For traffic**: Use option 9 (CSP) to avoid areas
✅ **For deliveries**: Use option 8 (Genetic Algorithm)
✅ **To compare**: Use option 10 to see all algorithms

## Common Issues

**Q: "Invalid node" error?**
A: Check spelling. Node names are case-sensitive.

**Q: Which algorithm is best?**
A: For single routes: A* (option 6)
   For multiple stops: Genetic Algorithm (option 8)

**Q: How to exit?**
A: Enter 0 or press Ctrl+C

## Next Steps

1. Try the quick examples above
2. Read USE_CASES.md for real scenarios
3. Run test_algorithms.py to see all algorithms
4. Read README.md for detailed documentation

Happy routing! 🚗💨
