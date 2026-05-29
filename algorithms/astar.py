import heapq

def manhattan_distance(pos1, pos2):
    """
    Computes the Manhattan distance heuristic between two 2D coordinates.
    Since we only allow orthogonal movements, Manhattan distance is the ideal heuristic.
    
    Args:
        pos1 (tuple): (x, y) coordinates of the first point.
        pos2 (tuple): (x, y) coordinates of the second point.
        
    Returns:
        int: The Manhattan distance.
    """
    return abs(pos1[0] - pos2[0]) + abs(pos1[1] - pos2[1])

def astar(grid, start_pos, goal_pos):
    """
    A* Search pathfinding algorithm on a grid using Manhattan distance heuristic.
    A* utilizes heuristics to optimize shortest pathfinding search efficiency.
    
    Args:
        grid (Grid): The navigation grid object.
        start_pos (tuple): (x, y) coordinate representing the start node.
        goal_pos (tuple): (x, y) coordinate representing the destination node.
        
    Returns:
        tuple: (path, visited_order)
            - path (list of tuples or None): List of (x, y) coordinates representing
              the reconstructed shortest path from start to goal. None if no path exists.
            - visited_order (list of tuples): Ordered list of (x, y) coordinates showing
              the order in which nodes were visited during search traversal.
    """
    # Reset all node attributes (parent pointers, g/h/f scores) before running the algorithm
    grid.reset_nodes()
    
    start_node = grid.get_node(*start_pos)
    goal_node = grid.get_node(*goal_pos)
    
    # Boundary checks and obstacle checks for start and goal nodes
    if not start_node or not goal_node:
        return None, []
    if start_node.is_obstacle or goal_node.is_obstacle:
        return None, []
        
    # Initialize start node metrics
    start_node.g_score = 0
    start_node.h_score = manhattan_distance(start_pos, goal_pos)
    start_node.f_score = start_node.g_score + start_node.h_score
    
    # Priority Queue for node expansion, initialized with the start node
    # Each entry in the heap is a tuple: (f_score, tie_breaker_counter, node)
    # The tie_breaker_counter prevents comparisons of the Node objects when f_scores are equal
    counter = 0
    open_set = []
    heapq.heappush(open_set, (start_node.f_score, counter, start_node))
    
    # Track coordinates in open_set for quick O(1) membership lookups
    open_set_hash = {start_pos}
    
    # Set of visited coordinates (closed set)
    visited = set()
    
    # List to record the order of node expansions (used for animation/visual feedback)
    visited_order = []
    
    path_found = False
    
    while open_set:
        # Retrieve node with the lowest f_score from the priority queue
        _, _, current_node = heapq.heappop(open_set)
        current_pos = (current_node.x, current_node.y)
        
        # Remove from our tracking set
        if current_pos in open_set_hash:
            open_set_hash.remove(current_pos)
            
        # If the node has already been fully explored, skip it
        if current_pos in visited:
            continue
            
        # Mark current node as visited and record its position
        visited.add(current_pos)
        visited_order.append(current_pos)
        
        # Check if we have arrived at the destination node
        if current_pos == goal_pos:
            path_found = True
            break
            
        # Explore neighbors of the current node
        for neighbor in grid.get_neighbors(current_node):
            neighbor_pos = (neighbor.x, neighbor.y)
            
            if neighbor_pos in visited:
                continue
                
            # Compute tentative g_score (weight of step is 1 on our unweighted grid)
            tentative_g_score = current_node.g_score + 1
            
            # If we found a shorter path to neighbor, update its scores
            if tentative_g_score < neighbor.g_score:
                neighbor.parent = current_node
                neighbor.g_score = tentative_g_score
                neighbor.h_score = manhattan_distance(neighbor_pos, goal_pos)
                neighbor.f_score = neighbor.g_score + neighbor.h_score

            # Always push the updated node into the priority queue.
            # Older entries become stale and will be skipped when popped.
            counter += 1
            heapq.heappush(open_set, (neighbor.f_score, counter, neighbor))
            open_set_hash.add(neighbor_pos)
                    
    # If the goal was not reached, return None for the path
    if not path_found:
        return None, visited_order
        
    # Reconstruct the shortest path by backtracking using node parents
    path = []
    current = goal_node
    while current is not None:
        path.append((current.x, current.y))
        current = current.parent
        
    # Reverse the path list to order it from start to goal
    path.reverse()
    
    return path, visited_order
