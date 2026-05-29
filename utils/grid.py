from utils.node import Node

class Grid:
    """
    Represents the grid-based environment for navigation.
    Coordinates range from (0, 0) at the bottom-left to (width-1, height-1) at the top-right.
    """
    def __init__(self, width, height):
        self.width = width
        self.height = height
        # Store nodes in a dictionary with (x, y) coordinates as keys
        self.nodes = {}
        for x in range(width):
            for y in range(height):
                self.nodes[(x, y)] = Node(x, y)
                
    def get_node(self, x, y):
        """
        Retrieves the Node at coordinates (x, y).
        
        Args:
            x (int): Horizontal index.
            y (int): Vertical index.
            
        Returns:
            Node or None: The Node object if coordinates are in bounds, else None.
        """
        return self.nodes.get((x, y))
        
    def set_obstacle(self, x, y, is_obstacle=True):
        """
        Designates a grid node as an obstacle/wall.
        
        Args:
            x (int): Horizontal index.
            y (int): Vertical index.
            is_obstacle (bool): True if the node should block movement.
        """
        node = self.get_node(x, y)
        if node:
            node.is_obstacle = is_obstacle
            
    def get_neighbors(self, node):
        """
        Retrieves the valid orthogonal (4-way) neighbors of a node.
        Diagonal movement is not permitted, which aligns with the Manhattan heuristic.
        
        Args:
            node (Node): The node whose neighbors we want to retrieve.
            
        Returns:
            list: List of valid neighboring Node objects (in-bounds and non-obstacles).
        """
        neighbors = []
        # Orthogonal direction offsets: (dx, dy)
        # Up, Down, Left, Right
        directions = [(0, 1), (0, -1), (-1, 0), (1, 0)]
        
        for dx, dy in directions:
            nx, ny = node.x + dx, node.y + dy
            neighbor = self.get_node(nx, ny)
            # Ensure the neighbor is within grid bounds and is not an obstacle
            if neighbor and not neighbor.is_obstacle:
                neighbors.append(neighbor)
                
        return neighbors

    def reset_nodes(self):
        """
        Resets the pathfinding-related attributes (parent, f/g/h scores)
        for all nodes in the grid to prepare for a new execution.
        """
        for node in self.nodes.values():
            node.reset()
