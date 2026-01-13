from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text

console = Console()

def print_banner():
    title = Text("Islamabad Route Finder", style="bold magenta", justify="center")
    subtitle = Text("Smart City Navigation System", style="dim cyan", justify="center")
    console.print(Panel(Text.assemble(title, "\n", subtitle), border_style="green", expand=False))

def print_task_menu():
    table = Table(title="Choose Task", show_header=True, header_style="bold yellow")
    table.add_column("Option", style="cyan", justify="center")
    table.add_column("Task", style="white")

    options = [
        ("1", "Emergency Route (Hospital / Police)"),
        ("2", "Daily Travel Route (Home → Office)"),
        ("3", "Delivery / Multi-Stop Route"),
        ("4", "Avoid Traffic / Blocked Roads"),
        ("5", "Explore Algorithms Manually"),
        ("0", "Exit")
    ]

    for opt, action in options:
        table.add_row(opt, action)

    console.print(table)

def print_menu():
    table = Table(title="Main Menu", show_header=True, header_style="bold yellow")
    table.add_column("Option", style="cyan", justify="center")
    table.add_column("Action", style="white")

    options = [
        ("1", "Find Path (BFS)"),
        ("2", "Find Path (DFS)"),
        ("3", "Find Path (IDS - Iterative Deepening)"),
        ("4", "Find Shortest Path (UCS - Uniform Cost)"),
        ("5", "Find Shortest Path (Dijkstra)"),
        ("6", "Find Optimized Path (A*)"),
        ("7", "Find Path (Hill Climbing - Local Search)"),
        ("8", "Optimize Multi-Stop Route (Genetic Algorithm)"),
        ("9", "Find Path with Constraints (CSP)"),
        ("10", "Compare All Algorithms"),
        ("11", "View Graph Data"),
        ("15", "Metropolitan Service Hub (Police / Delivery)"),
        ("0", "Exit")
    ]

    for opt, action in options:
        table.add_row(opt, action)
    
    console.print(table)

def print_path_result(algorithm_name, path, cost, visited_count=None):
    # Compact route summary for screenshots or quick reports
    console.print("\n" + "─" * 40)
    console.print(f"Route Summary — {algorithm_name}")
    console.print("─" * 40)

    if path:
        console.print(f"Start: {path[0]}")
        console.print(f"Goal: {path[-1]}")
        console.print(f"Algorithm Used: {algorithm_name}")
        console.print(f"Total Distance: {cost:.2f} km")
        if visited_count is not None:
            console.print(f"Nodes Expanded: {visited_count}")

        console.print("\nStep-by-step Route:")
        console.print(f"{ ' → '.join(path) }")
    else:
        console.print("[red]No path found[/red]")

    console.print("" + "─" * 40 + "\n")

def print_detailed_result(start, goal, algorithm_name, path, cost, visited_count=None, heuristic=None):
    # Friendly, detailed block
    console.print("\n" + "=" * 50)
    console.print(f"Result — {algorithm_name}")
    console.print("=" * 50)
    console.print(f"Start: {start}")
    console.print(f"Destination: {goal}")
    console.print(f"Algorithm Used: {algorithm_name}")
    console.print(f"Total Distance: {cost:.2f} km")
    if visited_count is not None:
        console.print(f"Nodes Expanded: {visited_count}")
    if heuristic:
        console.print(f"Heuristic Used: {heuristic}")

    console.print("\nStep-by-step Route:")
    if path:
        console.print(f"{ ' → '.join(path) }")
    else:
        console.print("[red]No path available with given constraints[/red]")

    console.print("\n" + "=" * 50 + "\n")

def print_comparison(results):
    table = Table(title="Algorithm Comparison", show_header=True, header_style="bold blue")
    table.add_column("Algorithm", style="cyan")
    table.add_column("Path Cost", style="green")
    table.add_column("Nodes Visited", style="magenta")
    table.add_column("Path Length", style="yellow")

    for res in results:
        cost_str = f"{res['cost']:.2f}" if res['cost'] != float('inf') else "inf"
        table.add_row(
            res['algorithm'], 
            cost_str, 
            str(res.get('visited', 'N/A')), 
            str(len(res['path']) - 1) if res['path'] else "0"
        )
    
    console.print(table)
