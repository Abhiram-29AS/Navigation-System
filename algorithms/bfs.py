from collections import deque

def bfs(grid, start_pos, goal_pos):
    """
    Breadth-First Search (BFS) algorithm to find the shortest path on a grid.
    BFS guarantees the shortest path in an unweighted grid environment.
    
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
    # Reset all node attributes (parent pointers, etc.) before running the algorithm
    grid.reset_nodes()
    
    start_node = grid.get_node(*start_pos)
    goal_node = grid.get_node(*goal_pos)
    
    # Boundary checks and obstacle checks for start and goal nodes
    if not start_node or not goal_node:
        return None, []
    if start_node.is_obstacle or goal_node.is_obstacle:
        return None, []
        
    # Queue for BFS traversal (holds nodes to be expanded)
    # Using collections.deque for efficient O(1) double-ended queue operations
    queue = deque([start_node])
    
    # Set to keep track of visited nodes to prevent redundant exploration
    visited = {start_pos}
    
    # List to record the order of node visits (used for animation/visual feedback)
    visited_order = []
    
    path_found = False
    
    while queue:
        # Dequeue the oldest node (First-In, First-Out behavior)
        current_node = queue.popleft()
        current_pos = (current_node.x, current_node.y)
        
        # Add to the chronological visit log
        visited_order.append(current_pos)
        
        # Check if we have arrived at the destination node
        if current_node == goal_node:
            path_found = True
            break
            
        # Explore neighbors of the current node
        for neighbor in grid.get_neighbors(current_node):
            neighbor_pos = (neighbor.x, neighbor.y)
            if neighbor_pos not in visited:
                # Mark as visited immediately upon adding to the queue
                visited.add(neighbor_pos)
                neighbor.parent = current_node
                queue.append(neighbor)
                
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
