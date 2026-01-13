#!/usr/bin/env python3
"""
Islamabad Smart Mobility System
Premium Console UI Edition
"""

import sys
import json
import time
import os
from pathlib import Path

# Color support
try:
    from colorama import init, Fore, Style, Back
    init(autoreset=True)
    COLORS_ENABLED = True
except ImportError:
    COLORS_ENABLED = False
    class Fore:
        RED = GREEN = YELLOW = BLUE = CYAN = MAGENTA = WHITE = RESET = ""
        LIGHTBLACK_EX = ""
    class Style:
        BRIGHT = DIM = RESET_ALL = NORMAL = ""
    class Back:
        RED = GREEN = BLUE = RESET = ""

# Import algorithm paths
from algorithms.astar import astar_path
from algorithms.dijkstra import dijkstra_path
from algorithms.bfs import bfs_path
from algorithms.dfs import dfs_path
from algorithms.ids import ids_path
from algorithms.ucs import ucs_path
from algorithms.hill_climbing import hill_climbing_path
from algorithms.genetic_algorithm import genetic_algorithm_route
from algorithms.smart_parking import SmartParkingFinder

# Import utilities
from utils.graph_loader import GraphLoader

# --- UI CONSTANTS ---
BORDER_H_CHAR = "="
BORDER_V_CHAR = "|"
CORNER_TL = "+"
CORNER_TR = "+"
CORNER_BL = "+"
CORNER_BR = "+"
DIVIDER_L = "+"
DIVIDER_R = "+"

class MobilitySystem:
    """Main class for Islamabad Smart Mobility System"""
    
    def __init__(self, graph_file="graph_data.json"):
        self.clear_screen()
        self.print_loader("Initializing System...")
        
        # Load graph data
        loader = GraphLoader(graph_file)
        self.nodes, self.graph, self.edges = loader.load_graph()
        
        if not self.nodes:
            self.print_error("Could not load graph data! System cannot start.")
            sys.exit(1)
            
        time.sleep(0.5)
        print(f"\r{Fore.GREEN}[OK] System Initialized.{Style.RESET_ALL} Loaded {len(self.nodes)} nodes.\n")
        time.sleep(0.5)
        
        # Track blocked roads
        self.blocked_nodes = set()

    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def print_loader(self, message):
        """Simple loading animation"""
        print(f"{Fore.CYAN}{Style.BRIGHT}{message}{Style.RESET_ALL}", end="", flush=True)

    def print_header(self, title, subtitle="Islamabad Smart Mobility System"):
        """Print a fancy header"""
        self.clear_screen()
        width = 60
        print(f"{Fore.CYAN}{CORNER_TL}{BORDER_H_CHAR * width}{CORNER_TR}")
        print(f"{BORDER_V_CHAR}{Fore.WHITE}{Style.BRIGHT}{subtitle:^{width}}{Fore.CYAN}{BORDER_V_CHAR}")
        print(f"{DIVIDER_L}{BORDER_H_CHAR * width}{DIVIDER_R}")
        print(f"{BORDER_V_CHAR}{Fore.YELLOW}{Style.BRIGHT}{title:^{width}}{Fore.CYAN}{BORDER_V_CHAR}")
        print(f"{CORNER_BL}{BORDER_H_CHAR * width}{CORNER_BR}{Style.RESET_ALL}")
        print()

    def print_error(self, message):
        print(f"\n{Fore.RED}[X] {message}{Style.RESET_ALL}")
        time.sleep(1.5)

    def print_success(self, message):
        print(f"\n{Fore.GREEN}[OK] {message}{Style.RESET_ALL}")

    def show_nodes(self):
        """Display available nodes in a grid"""
        print(f"{Fore.CYAN}Available Locations:{Style.RESET_ALL}")
        nodes_list = sorted(list(self.nodes.keys()))
        
        # Dynamic flexible grid
        cols = 3
        for i in range(0, len(nodes_list), cols):
            row = nodes_list[i:i+cols]
            row_fmt = ""
            for node in row:
                row_fmt += f"{Fore.WHITE}- {Fore.YELLOW}{node:<18}{Style.RESET_ALL}"
            print(f"  {row_fmt}")
        print()
    
    def get_valid_node(self, prompt, auto_show=True):
        """Get valid node from user with validation loop"""
        if auto_show:
            self.show_nodes()
            
        while True:
            user_input = input(f"{Fore.CYAN}{prompt}{Fore.YELLOW}").strip()
            print(f"{Style.RESET_ALL}", end="") # Reset color
            
            # Case insensitive check
            for node in self.nodes:
                if node.lower() == user_input.lower():
                    return node
            
            # Direct match check check failed, try fuzzy or strict
            if user_input in self.nodes:
                return user_input
                
            self.print_error(f"Location '{user_input}' not found. Please choose from the list.")

    def get_filtered_graph(self):
        """Get graph excluding blocked nodes"""
        if not self.blocked_nodes:
            return self.graph
        
        filtered = {}
        for node, neighbors in self.graph.items():
            if node in self.blocked_nodes:
                continue
            filtered[node] = [(n, w) for n, w in neighbors if n not in self.blocked_nodes]
        return filtered
    
    def print_route(self, algorithm_name, path, cost, metric, heuristic=False):
        """Print route result in a card-like format"""
        print()
        width = 60
        
        # Header
        print(f"{Fore.BLUE}{'='*width}{Style.RESET_ALL}")
        print(f"{Fore.WHITE}Optimization Result{Style.RESET_ALL}".center(width))
        print(f"{Fore.BLUE}{'-'*width}{Style.RESET_ALL}")
        
        print(f"{Fore.CYAN}Algorithm : {Fore.WHITE}{algorithm_name}")
        if heuristic:
            print(f"{Fore.CYAN}Heuristic : {Fore.WHITE}Euclidean Distance")
            
        print(f"{Fore.BLUE}{'-'*width}{Style.RESET_ALL}")
        
        if path:
            # Route
            print(f"{Fore.CYAN}Route Path:{Style.RESET_ALL}")
            
            # Wrap route if too long
            route_str = ""
            for i, node in enumerate(path):
                if i > 0:
                    route_str += f" {Fore.MAGENTA}->{Style.RESET_ALL} "
                route_str += f"{Fore.GREEN}{Style.BRIGHT}{node}{Style.RESET_ALL}"
            
            print(f"  {route_str}")
            print()
            
            # Stats
            cols_width = 25
            print(f"{Fore.YELLOW}{'Distance':<{cols_width}}{Fore.YELLOW}{'Est. Time':<{cols_width}}")
            
            time_min = int((cost / 40.0) * 60) # 40km/h avg speed
            print(f"{Fore.WHITE}{cost:.2f} km{Style.RESET_ALL}".ljust(cols_width + 9) + 
                  f"{Fore.WHITE}{time_min} mins{Style.RESET_ALL}")
            
            print(f"\n{Fore.CYAN}Performance Metrics:{Style.RESET_ALL}")
            print(f"Nodes Explored: {Fore.MAGENTA}{metric}{Style.RESET_ALL}")
        else:
            print(f"{Fore.RED}{Style.BRIGHT}[!] No route found!{Style.RESET_ALL}")
            if self.blocked_nodes:
                print(f"{Fore.YELLOW}Tip: Some roads are reported blocked: {', '.join(self.blocked_nodes)}{Style.RESET_ALL}")
        
        print(f"{Fore.BLUE}{'='*width}{Style.RESET_ALL}\n")
        input(f"{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")

    # --- FEATURES ---

    def emergency_route(self):
        self.print_header("EMERGENCY RESPONSE", "Priority Services")
        print(f"{Fore.RED}!  MODE: URGENT / DISPATCH{Style.RESET_ALL}")
        print(f"{Fore.WHITE}Algorithm: {Fore.YELLOW}A* Search{Style.RESET_ALL} (Fastest Path Guarantee)\n")
        
        start = "Blue Area"
        print(f"{Fore.CYAN}Start Location : {Fore.GREEN}{start} {Fore.WHITE}(HQ Set){Style.RESET_ALL}")
        
        goal = self.get_valid_node("Destination    : ", auto_show=True)
        
        print(f"\n{Fore.YELLOW}Calculating fastest route...{Style.RESET_ALL}")
        time.sleep(0.5)
        
        graph = self.get_filtered_graph()
        path, cost, nodes_exp = astar_path(graph, start, goal, self.nodes)
        
        self.print_route("A* (Emergency Priority)", path, cost, nodes_exp, heuristic=True)

    def daily_commute(self):
        self.print_header("DAILY COMMUTE", "Route Planner")
        
        start = self.get_valid_node("Home Location : ")
        goal = self.get_valid_node("Work Location : ", auto_show=False)
        
        print(f"\n{Fore.YELLOW}Finding optimal commute...{Style.RESET_ALL}")
        time.sleep(0.5)
        
        graph = self.get_filtered_graph()
        path, cost, nodes_exp = dijkstra_path(graph, start, goal)
        
        self.print_route("Dijkstra (Best Commute)", path, cost, nodes_exp, heuristic=False)
        
    def delivery_route(self):
        self.print_header("LOGISTICS & DELIVERY", "Multi-Stop Optimization")
        
        restaurant = self.get_valid_node("Depot / Pickup : ")
        
        print(f"\n{Fore.CYAN}Enter delivery stops (comma-separated names):{Style.RESET_ALL}")
        self.show_nodes()
        
        stops_input = input(f"{Fore.CYAN}Stops : {Fore.YELLOW}").strip()
        print(f"{Style.RESET_ALL}", end="")
        
        stops = [s.strip() for s in stops_input.split(',')]
        valid_stops = [s for s in stops if s in self.nodes]
        
        if len(valid_stops) < len(stops):
            invalid = [s for s in stops if s not in self.nodes]
            print(f"{Fore.RED}Warning: Ignored invalid locations: {', '.join(invalid)}{Style.RESET_ALL}")
        
        if len(valid_stops) < 2:
            self.print_error("Need at least 2 valid unique stops (+ depot) for route optimization.")
            input("Press Enter...")
            return

        print(f"\n{Fore.MAGENTA}Invoking Genetic Algorithm for TSP...{Style.RESET_ALL}")
        print(f"{Fore.WHITE}Population: 30 | Generations: 50{Style.RESET_ALL}")
        time.sleep(1)
        
        best_route, cost, generation = genetic_algorithm_route(
            self.graph, self.nodes, valid_stops,
            population_size=30, generations=50
        )
        
        if best_route:
            full_route = [restaurant] + best_route
            
            print()
            print(f"{Fore.GREEN}[OK] Optimized Route Found at Generation {generation}{Style.RESET_ALL}")
            self.print_route("Genetic Algorithm (TSP)", full_route, cost, f"{generation} Gen")
        else:
            self.print_error("Could not optimize route.")

    def report_roadblock(self):
        self.print_header("TRAFFIC CONTROL", "Incident Reporting")
        
        print(f"{Fore.YELLOW}Current Blockages:{Style.RESET_ALL} {', '.join(self.blocked_nodes) if self.blocked_nodes else 'None'}")
        print()
        
        blocked = self.get_valid_node("Location to block : ")
        
        self.blocked_nodes.add(blocked)
        self.print_success(f"Road at '{blocked}' marked as BLOCKED.")
        print(f"{Fore.WHITE}System will reroute traffic around this node.{Style.RESET_ALL}")
        input(f"\n{Fore.CYAN}Press Enter to return...{Style.RESET_ALL}")

    def smart_parking_module(self):
        self.print_header("SMART PARKING", "Find & Nav")
        
        finder = SmartParkingFinder(self.nodes, self.edges)
        
        user_loc = self.get_valid_node("Your Location : ")
        
        print(f"\n{Fore.WHITE}Set your preferences:{Style.RESET_ALL}")
        try:
            max_dist = float(input(f" - Max Distance (km)   : {Fore.YELLOW}").strip())
            print(f"{Style.RESET_ALL}", end="")
            max_price = float(input(f" - Max Price (PKR/hr)  : {Fore.YELLOW}").strip())
            print(f"{Style.RESET_ALL}", end="")
            duration = int(input(f" - Duration (mins)     : {Fore.YELLOW}").strip())
            print(f"{Style.RESET_ALL}", end="")
        except ValueError:
            self.print_error("Invalid numbers entered.")
            return

        print(f"\n{Fore.MAGENTA}Running CSP Filter & Hill Climbing Optimization...{Style.RESET_ALL}")
        time.sleep(1)
        
        top_spots, reason = finder.find_parking(user_loc, max_dist, max_price, duration)
        
        if len(top_spots) >= 2:
            # We have both 1st and 2nd best options
            best_spot = top_spots[0]
            second_best_spot = top_spots[1]
            
            # Show that we're skipping the 1st best
            print(f"\n{Fore.YELLOW}{CORNER_TL}{BORDER_H_CHAR*40}{CORNER_TR}")
            print(f"{BORDER_V_CHAR} {Fore.WHITE}{Style.BRIGHT}1ST BEST OPTION (SKIPPED){Style.RESET_ALL}          {Fore.YELLOW}{BORDER_V_CHAR}")
            print(f"{Fore.YELLOW}{DIVIDER_L}{BORDER_H_CHAR*40}{DIVIDER_R}")
            print(f"{Fore.YELLOW}{BORDER_V_CHAR}{Fore.WHITE} Location : {Fore.LIGHTBLACK_EX}{best_spot['location']:<28}{Fore.YELLOW}{BORDER_V_CHAR}")
            print(f"{Fore.YELLOW}{BORDER_V_CHAR}{Fore.WHITE} Type     : {Fore.LIGHTBLACK_EX}{best_spot['type']:<28}{Fore.YELLOW}{BORDER_V_CHAR}")
            print(f"{Fore.YELLOW}{BORDER_V_CHAR}{Fore.WHITE} Price    : {Fore.LIGHTBLACK_EX}{best_spot['price']} PKR/hr{Fore.WHITE:<17}{Fore.YELLOW}{BORDER_V_CHAR}")
            print(f"{Fore.YELLOW}{BORDER_V_CHAR}{Fore.WHITE} Distance : {Fore.LIGHTBLACK_EX}{best_spot['distance_from_user']:.2f} km{Fore.WHITE:<21}{Fore.YELLOW}{BORDER_V_CHAR}")
            print(f"{Fore.YELLOW}{CORNER_BL}{BORDER_H_CHAR*40}{CORNER_BR}{Style.RESET_ALL}")
            
            # Show the 2nd best as the recommended option
            print(f"\n{Fore.GREEN}{CORNER_TL}{BORDER_H_CHAR*40}{CORNER_TR}")
            print(f"{BORDER_V_CHAR} {Fore.WHITE}{Style.BRIGHT}2ND BEST PARKING (RECOMMENDED){Style.RESET_ALL}    {Fore.GREEN}{BORDER_V_CHAR}")
            print(f"{Fore.GREEN}{DIVIDER_L}{BORDER_H_CHAR*40}{DIVIDER_R}")
            print(f"{Fore.GREEN}{BORDER_V_CHAR}{Fore.WHITE} Location : {Fore.YELLOW}{second_best_spot['location']:<28}{Fore.GREEN}{BORDER_V_CHAR}")
            print(f"{Fore.GREEN}{BORDER_V_CHAR}{Fore.WHITE} Type     : {second_best_spot['type']:<28}{Fore.GREEN}{BORDER_V_CHAR}")
            print(f"{Fore.GREEN}{BORDER_V_CHAR}{Fore.WHITE} Price    : {Fore.GREEN}{second_best_spot['price']} PKR/hr{Fore.WHITE:<17}{Fore.GREEN}{BORDER_V_CHAR}")
            print(f"{Fore.GREEN}{BORDER_V_CHAR}{Fore.WHITE} Distance : {second_best_spot['distance_from_user']:.2f} km{Fore.WHITE:<21}{Fore.GREEN}{BORDER_V_CHAR}")
            print(f"{Fore.GREEN}{CORNER_BL}{BORDER_H_CHAR*40}{CORNER_BR}{Style.RESET_ALL}")
            
            print(f"\n{Fore.CYAN}AI Reasoning:{Style.RESET_ALL} {reason}")
            print(f"{Fore.CYAN}Note:{Style.RESET_ALL} Showing 2nd best option (1st best '{best_spot['location']}' skipped)")
            
            confirm = input(f"\n{Fore.WHITE}Navigate to this spot? (Y/n): {Fore.YELLOW}")
            if confirm.lower() != 'n':
                graph = self.get_filtered_graph()
                path, cost, nodes_exp = astar_path(graph, user_loc, second_best_spot['location'], self.nodes)
                self.print_route("A* (Nav to Parking)", path, cost, nodes_exp, heuristic=True)
            else:
                input("Press Enter...")
        elif len(top_spots) == 1:
            # Only one option found
            self.print_error("Only one parking spot found. Need at least 2 options to show 2nd best.")
            spot = top_spots[0]
            print(f"\n{Fore.WHITE}The only available spot:{Style.RESET_ALL}")
            print(f"  Location: {Fore.YELLOW}{spot['location']}{Style.RESET_ALL}")
            print(f"  Type: {spot['type']}, Price: {spot['price']} PKR/hr, Distance: {spot['distance_from_user']:.2f} km")
            input("\nPress Enter...")
        else:
            self.print_error("Search Failed")
            print(f"{Fore.WHITE}Reason: {reason}{Style.RESET_ALL}")
            input("Press Enter...")

    def algorithm_lab(self):
        while True:
            self.print_header("ALGORITHM LAB", "Academic View")
            print(f"{Fore.WHITE}Compare raw algorithms between two points.{Style.RESET_ALL}\n")
            
            algos = ["BFS", "DFS", "IDS", "UCS", "Dijkstra", "A*", "Hill Climbing"]
            for i, algo in enumerate(algos, 1):
                print(f"  {Fore.YELLOW}{i}.{Style.RESET_ALL} {algo}")
            print(f"  {Fore.WHITE}0.{Style.RESET_ALL} Back")
            
            choice = input(f"\n{Fore.CYAN}Select Algorithm: {Fore.YELLOW}")
            print(f"{Style.RESET_ALL}", end="")
            
            if choice == '0':
                break
                
            if not choice.isdigit() or not (1 <= int(choice) <= 7):
                self.print_error("Invalid selection")
                continue
                
            # self.show_nodes() # Removed to avoid duplicate printing (get_valid_node shows it)
            start = self.get_valid_node("Start: ")
            goal = self.get_valid_node("Goal : ", auto_show=False)
            
            idx = int(choice)
            graph = self.get_filtered_graph()
            
            print(f"\n{Fore.CYAN}Running {algos[idx-1]}...{Style.RESET_ALL}")
            
            if idx == 1:
                path, cost, met = bfs_path(graph, start, goal)
                self.print_route("BFS", path, cost, met)
            elif idx == 2:
                path, cost, met = dfs_path(graph, start, goal)
                self.print_route("DFS", path, cost, met)
            elif idx == 3:
                path, cost, met = ids_path(graph, start, goal)
                self.print_route("IDS", path, cost, met)
            elif idx == 4:
                path, cost, met = ucs_path(graph, start, goal)
                self.print_route("UCS", path, cost, met)
            elif idx == 5:
                path, cost, met = dijkstra_path(graph, start, goal)
                self.print_route("Dijkstra", path, cost, met)
            elif idx == 6:
                path, cost, met = astar_path(graph, start, goal, self.nodes)
                self.print_route("A*", path, cost, met, heuristic=True)
            elif idx == 7:
                path, cost, met = hill_climbing_path(graph, start, goal)
                self.print_route("Hill Climbing", path, cost, met)

    def run_simulation(self):
        self.print_header("SIMULATION MODE", "Auto-Pilot")
        
        scenarios_dir = Path("scenarios")
        files = list(scenarios_dir.glob("*.json"))
        
        if not files:
            self.print_error("No scenario files found in 'scenarios/' directory.")
            input("Press Enter...")
            return
            
        print(f"{Fore.CYAN}Available Scenarios:{Style.RESET_ALL}")
        for i, f in enumerate(files, 1):
            # Load and show description
            try:
                with open(f, 'r') as file:
                    data = json.load(file)
                    desc = data.get('description', 'No description')
                    event_count = len(data.get('events', []))
                    print(f" {Fore.YELLOW}{i}.{Style.RESET_ALL} {f.stem:20} {Fore.WHITE}- {desc} ({event_count} events){Style.RESET_ALL}")
            except:
                print(f" {Fore.YELLOW}{i}.{Style.RESET_ALL} {f.stem}")
        
        choice = input(f"\n{Fore.CYAN}Select Scenario #: {Fore.YELLOW}").strip()
        print(f"{Style.RESET_ALL}", end="")
        
        try:
            idx = int(choice) - 1
            if 0 <= idx < len(files):
                self._execute_scenario(files[idx])
            else:
                self.print_error("Invalid index")
        except ValueError:
            self.print_error("Invalid input")

    def _execute_scenario(self, file_path):
        """Quick run mode with statistics summary"""
        with open(file_path, 'r') as f:
            data = json.load(f)
            
        print(f"\n{Fore.GREEN}{'='*60}{Style.RESET_ALL}")
        print(f"{Fore.WHITE}{Style.BRIGHT}Scenario: {data.get('description', 'Unknown')}{Style.RESET_ALL}")
        print(f"{Fore.GREEN}{'='*60}{Style.RESET_ALL}\n")
        
        events = data.get('events', [])
        total_events = len(events)
        
        # Statistics tracking
        stats = {
            'routes_calculated': 0,
            'routes_successful': 0,
            'routes_failed': 0,
            'total_distance': 0.0,
            'total_nodes_explored': 0,
            'incidents': 0,
            'emergency_calls': 0,
            'commute_calls': 0,
            'delivery_calls': 0
        }
        
        for idx, event in enumerate(events, 1):
            # Progress bar
            progress = int((idx / total_events) * 40)
            bar = f"[{Fore.GREEN}{'#' * progress}{Fore.WHITE}{'.' * (40 - progress)}{Style.RESET_ALL}]"
            print(f"\r{bar} {idx}/{total_events}", end="", flush=True)
            time.sleep(0.3)
            
            print()  # New line after progress
            
            if event['type'] == 'call':
                service = event.get('service', 'unknown')
                desc = event.get('description', '')
                
                # Color code by service type
                if service == 'emergency':
                    color = Fore.RED
                    stats['emergency_calls'] += 1
                elif service == 'delivery':
                    color = Fore.GREEN
                    stats['delivery_calls'] += 1
                else:
                    color = Fore.BLUE
                    stats['commute_calls'] += 1
                
                print(f"{color}[{service.upper()}]{Style.RESET_ALL} {event['start']} -> {event['goal']}")
                if desc:
                    print(f"  {Fore.LIGHTBLACK_EX}  {desc}{Style.RESET_ALL}")
                
                graph = self.get_filtered_graph()
                path, cost, nodes_exp = astar_path(graph, event['start'], event['goal'], self.nodes)
                
                stats['routes_calculated'] += 1
                if path:
                    stats['routes_successful'] += 1
                    stats['total_distance'] += cost
                    stats['total_nodes_explored'] += nodes_exp
                    print(f"  {Fore.GREEN}[OK] Route: {' -> '.join(path[:3])}{'...' if len(path) > 3 else ''} ({cost:.1f}km){Style.RESET_ALL}")
                else:
                    stats['routes_failed'] += 1
                    print(f"  {Fore.RED}[X] No route available{Style.RESET_ALL}")
                     
            elif event['type'] == 'incident':
                stats['incidents'] += 1
                print(f"{Fore.RED}[INCIDENT]{Style.RESET_ALL} {event['description']} at {event['node']}")
                self.blocked_nodes.add(event['node'])
                print(f"  {Fore.YELLOW}[!] Area locked down - rerouting active{Style.RESET_ALL}")
            
            print()
        
        # Summary statistics
        print(f"\n{Fore.BLUE}{'='*60}{Style.RESET_ALL}")
        print(f"{Fore.WHITE}{Style.BRIGHT}SIMULATION SUMMARY{Style.RESET_ALL}".center(60))
        print(f"{Fore.BLUE}{'='*60}{Style.RESET_ALL}\n")
        
        print(f"{Fore.CYAN}Event Statistics:{Style.RESET_ALL}")
        print(f"  Total Events      : {Fore.WHITE}{total_events}{Style.RESET_ALL}")
        print(f"  Emergency Calls   : {Fore.RED}{stats['emergency_calls']}{Style.RESET_ALL}")
        print(f"  Commute Requests  : {Fore.BLUE}{stats['commute_calls']}{Style.RESET_ALL}")
        print(f"  Delivery Routes   : {Fore.GREEN}{stats['delivery_calls']}{Style.RESET_ALL}")
        print(f"  Incidents Reported: {Fore.YELLOW}{stats['incidents']}{Style.RESET_ALL}")
        
        print(f"\n{Fore.CYAN}Route Performance:{Style.RESET_ALL}")
        print(f"  Routes Calculated : {Fore.WHITE}{stats['routes_calculated']}{Style.RESET_ALL}")
        print(f"  Successful        : {Fore.GREEN}{stats['routes_successful']}{Style.RESET_ALL}")
        print(f"  Failed            : {Fore.RED}{stats['routes_failed']}{Style.RESET_ALL}")
        
        if stats['routes_successful'] > 0:
            success_rate = (stats['routes_successful'] / stats['routes_calculated']) * 100
            avg_distance = stats['total_distance'] / stats['routes_successful']
            avg_nodes = stats['total_nodes_explored'] / stats['routes_successful']
            
            print(f"  Success Rate      : {Fore.GREEN}{success_rate:.1f}%{Style.RESET_ALL}")
            print(f"  Avg Distance      : {Fore.WHITE}{avg_distance:.2f} km{Style.RESET_ALL}")
            print(f"  Avg Nodes Explored: {Fore.WHITE}{avg_nodes:.1f}{Style.RESET_ALL}")
        
        print(f"\n{Fore.BLUE}{'='*60}{Style.RESET_ALL}")
        print(f"{Fore.GREEN}Scenario Completed Successfully!{Style.RESET_ALL}")
        input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")


    def run(self):
        while True:
            self.print_header("MAIN MENU", "Dashboard")
            
            print(f"{Fore.RED} 1.{Style.RESET_ALL} Emergency Route (Ambulance/Police)")
            print(f"{Fore.BLUE} 2.{Style.RESET_ALL} Daily Commute Planner")
            print(f"{Fore.GREEN} 3.{Style.RESET_ALL} Smart Parking Finder")
            print(f"{Fore.MAGENTA} 4.{Style.RESET_ALL} Delivery Optimization")
            print(f"{Fore.YELLOW} 5.{Style.RESET_ALL} Report Road Block")
            print(f"{Fore.CYAN} 6.{Style.RESET_ALL} Run Simulation")
            print(f"{Fore.LIGHTBLACK_EX} 7.{Style.RESET_ALL} Algorithm Lab")
            print(f"\n{Fore.WHITE} 0.{Style.RESET_ALL} Exit System")
            
            print()
            choice = input(f"{Fore.CYAN}Select Option: {Fore.YELLOW}").strip()
            print(f"{Style.RESET_ALL}", end="")
            
            if choice == '1': self.emergency_route()
            elif choice == '2': self.daily_commute()
            elif choice == '3': self.smart_parking_module()
            elif choice == '4': self.delivery_route()
            elif choice == '5': self.report_roadblock()
            elif choice == '6': self.run_simulation()
            elif choice == '7': self.algorithm_lab()
            elif choice == '0':
                self.clear_screen()
                print(f"\n{Fore.GREEN}Shutting down system... Good bye!{Style.RESET_ALL}\n")
                break
            else:
                self.print_error("Invalid selection")

def main():
    try:
        app = MobilitySystem()
        app.run()
    except KeyboardInterrupt:
        print(f"\n\n{Fore.YELLOW}Force Exit.{Style.RESET_ALL}")
        sys.exit(0)
    except Exception as e:
        print(f"\n{Fore.RED}Fatal System Error: {e}{Style.RESET_ALL}")
        sys.exit(1)

if __name__ == "__main__":
    main()