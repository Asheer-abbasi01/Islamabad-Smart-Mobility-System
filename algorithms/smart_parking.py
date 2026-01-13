import random
import math

class SmartParkingFinder:
    """
    Smart Parking Finder using CSP (Constraint Satisfaction Problem)
    and Hill Climbing optimization.
    """
    
    def __init__(self, nodes, edges):
        self.nodes = nodes
        self.edges = edges
        # Mock parking spots database
        # Associated with graph nodes
        self.parking_spots = self._generate_parking_spots()
        
    def _generate_parking_spots(self):
        """Generate dummy parking spots for the nodes"""
        spots = []
        spot_id = 1
        
        # Create 2-3 spots for each node with random properties
        for node in self.nodes:
            # Randomize number of spots per node
            num_spots = random.randint(1, 3)
            
            for _ in range(num_spots):
                spot = {
                    "id": spot_id,
                    "location": node,
                    "price": random.choice([20, 30, 50, 70, 100]), # Hourly rate
                    "max_time": random.choice([30, 60, 120, 240, 480]), # Minutes
                    "available": random.random() > 0.2, # 80% chance of being available
                    "type": random.choice(["Street", "Garage", "Lot"])
                }
                spots.append(spot)
                spot_id += 1
                
        return spots

    def _get_distance(self, node1, node2):
        """Calculate Euclidean distance between two nodes"""
        p1 = self.nodes[node1]
        p2 = self.nodes[node2]
        return math.sqrt((p1['x'] - p2['x'])**2 + (p1['y'] - p2['y'])**2)

    def find_parking(self, user_location, max_distance, max_price, duration):
        """
        Main method to find best parking spot.
        1. CSP Filtering
        2. Hill Climbing Optimization
        Returns: (list of top spots, reasoning message)
        """
        
        # --- PHASE 1: CSP (Constraint Satisfaction Problem) ---
        # --- PHASE 1: CSP (Constraint Satisfaction Problem) ---
        # print(f"DEBUG: Starting CSP Filtering...") # Removed for UI cleanliness
        valid_spots = []
        valid_spots = []
        
        for spot in self.parking_spots:
            # Constraint 1: Availability
            if not spot['available']:
                continue
                
            # Constraint 2: Distance Threshold
            # We calculate straight line distance for CSP check to be fast
            dist = self._get_distance(user_location, spot['location'])
            spot['distance_from_user'] = dist # Store for heuristic
            
            if dist > max_distance:
                continue
                
            # Constraint 3: Price Limit
            if spot['price'] > max_price:
                continue
                
            # Constraint 4: Time Duration
            if spot['max_time'] < duration:
                continue
                
            valid_spots.append(spot)
            
        if not valid_spots:
            return [], "CSP Failure: No valid spots found satisfying all constraints."

        # --- PHASE 2: Hill Climbing Search ---
        # --- PHASE 2: Hill Climbing Search ---
        # print(f"DEBUG: Starting Hill Climbing on {len(valid_spots)} valid spots...")

        
        # Optimization: Random Restart Hill Climbing
        # To avoid bad local optima, we can try multiple starts if needed, 
        # but for this specific prompt "Hill climbing stuck at bad local optimum -> random restart"
        # implies we should implement the restart logic.
        
        # Track all local optima found
        local_optima = []
        
        # Attempt up to 3 restarts
        for restart in range(3):
            current_spot = random.choice(valid_spots)
            current_score = self._calculate_heuristic(current_spot)
            
            while True:
                neighbors = self._get_neighbors(current_spot, valid_spots)
                found_better = False
                
                # Look for a better neighbor
                for neighbor in neighbors:
                    neighbor_score = self._calculate_heuristic(neighbor)
                    
                    if neighbor_score < current_score:
                        current_spot = neighbor
                        current_score = neighbor_score
                        found_better = True
                        break # First Choice Hill Climbing (or Best Choice if we scanned all)
                
                if not found_better:
                    # Local Optimum reached
                    break
            
            # Store this local optimum with its score
            local_optima.append((current_spot, current_score))
        
        # Sort all found optima by score to get best and second-best
        local_optima.sort(key=lambda x: x[1])
        
        # Extract top spots (remove duplicates by id)
        top_spots = []
        seen_ids = set()
        for spot, score in local_optima:
            if spot['id'] not in seen_ids:
                top_spots.append(spot)
                seen_ids.add(spot['id'])
            if len(top_spots) >= 2:
                break
        
        # If we don't have 2 unique spots, try to get more from valid_spots
        if len(top_spots) < 2:
            for spot in valid_spots:
                if spot['id'] not in seen_ids:
                    top_spots.append(spot)
                    seen_ids.add(spot['id'])
                if len(top_spots) >= 2:
                    break
                
        return top_spots, f"Optimal spot found after {restart+1} restarts."

    def _calculate_heuristic(self, spot):
        """
        Heuristic Function:
        Minimize Distance (primary) and Price (secondary).
        H = w1 * distance + w2 * price
        """
        w1 = 10.0 # Weight for distance (km)
        w2 = 0.5  # Weight for price (PKR)
        
        h = (w1 * spot['distance_from_user']) + (w2 * spot['price'])
        return h

    def _get_neighbors(self, current_spot, all_spots):
        """
        Define neighbors. 
        In a list, neighbors could be just other random spots, 
        or spots geographically close. 
        For simplicity and effective search, let's pick a few random valid spots 
        as 'neighbors' in the state space to compare against.
        """
        # Return 3 random other spots to compare
        if len(all_spots) < 4:
            return [s for s in all_spots if s != current_spot]
            
        neighbors = []
        for _ in range(3):
            s = random.choice(all_spots)
            if s != current_spot and s not in neighbors:
                neighbors.append(s)
        return neighbors