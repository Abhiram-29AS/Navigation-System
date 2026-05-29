class Node:
    """
    Represents a single cell (node) in the pathfinding grid.
    
    Attributes:
        x (int): Horizontal coordinate of the node.
        y (int): Vertical coordinate of the node.
        is_obstacle (bool): True if the node is an obstacle/wall.
        parent (Node): Reference to the parent node for reconstructing the path.
        g_score (float): A* distance cost from start to this node.
        h_score (float): A* heuristic cost (estimated Manhattan distance to goal).
        f_score (float): A* total cost (f_score = g_score + h_score).
    """
    def __init__(self, x, y, is_obstacle=False):
        self.x = x
        self.y = y
        self.is_obstacle = is_obstacle
        
        # Helper for reconstructing the shortest path
        self.parent = None
        
        # A* specific metric parameters
        self.g_score = float('inf')
        self.h_score = float('inf')
        self.f_score = float('inf')
        
    def reset(self):
        """
        Resets the node's pathfinding attributes to default values.
        This prepares the node for a new pathfinding execution.
        """
        self.parent = None
        self.g_score = float('inf')
        self.h_score = float('inf')
        self.f_score = float('inf')

    def __repr__(self):
        return f"Node({self.x}, {self.y}, obstacle={self.is_obstacle})"
