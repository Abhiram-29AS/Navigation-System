import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

class InteractiveGridSelector:
    """
    Opens an interactive Matplotlib window allowing the user to design the grid.
    Features:
      - 1st Click: Places the START node (Green)
      - 2nd Click: Places the GOAL node (Red)
      - Subsequent Drag Left-Click: Draws grey obstacle walls
      - Subsequent Drag Right-Click: Erases obstacle walls
      - Pressing 'R': Resets the selection state
      - Pressing ENTER: Saves the grid layout and launches search comparison
    """
    def __init__(self, width=20, height=20):
        self.width = width
        self.height = height
        
        self.start_pos = None
        self.goal_pos = None
        self.obstacles = set()
        
        self.is_drawing = False
        self.draw_mode = True  # True = Draw, False = Erase
        
        # Color palette (RGB, matching dark theme)
        self.COLOR_EMPTY = [0.12, 0.12, 0.12]
        self.COLOR_OBSTACLE = [0.32, 0.32, 0.32]
        self.COLOR_START = [0.06, 0.725, 0.506]
        self.COLOR_GOAL = [0.937, 0.267, 0.267]
        
    def _style_axes(self, ax, width, height):
        """Applies grid styling and limits."""
        ax.set_xlim(-0.5, width - 0.5)
        ax.set_ylim(-0.5, height - 0.5)
        ax.set_xticks(np.arange(-0.5, width, 1), minor=True)
        ax.set_yticks(np.arange(-0.5, height, 1), minor=True)
        ax.grid(which='minor', color='#262626', linestyle='-', linewidth=1.5)
        ax.tick_params(which='both', bottom=False, left=False, labelbottom=False, labelleft=False)
        for spine in ax.spines.values():
            spine.set_color('#444444')
            spine.set_linewidth(1.5)

    def draw(self):
        """Redraws the grid matrix and updates the title based on the setup state."""
        # Fill grid with background
        self.matrix.fill(0.12)
        
        # Draw obstacles
        for ox, oy in self.obstacles:
            self.matrix[oy, ox] = self.COLOR_OBSTACLE
            
        # Draw start node
        if self.start_pos:
            sx, sy = self.start_pos
            self.matrix[sy, sx] = self.COLOR_START
            
        # Draw goal node
        if self.goal_pos:
            gx, gy = self.goal_pos
            self.matrix[gy, gx] = self.COLOR_GOAL
            
        self.im.set_data(self.matrix)
        
        # Guide user using dynamic title changes
        if not self.start_pos:
            self.ax.set_title("[Step 1 of 3] Click on the grid to place the START node (Green)", color='#10b981', fontsize=11, pad=10, fontweight='semibold')
        elif not self.goal_pos:
            self.ax.set_title("[Step 2 of 3] Click on the grid to place the GOAL node (Red)", color='#ef4444', fontsize=11, pad=10, fontweight='semibold')
        else:
            self.ax.set_title("[Step 3 of 3] Drag Left-Click to DRAW | Drag Right-Click to ERASE\nPress ENTER to run algorithms | Press 'R' to reset", color='#e5e5e5', fontsize=11, pad=10)
            
        self.fig.canvas.draw_idle()

    def on_click(self, event):
        """Handles mouse click presses."""
        if event.inaxes is None:
            return
            
        # Convert floating point click values to nearest integer grid coordinates
        x = int(round(event.xdata))
        y = int(round(event.ydata))
        
        # Clamp within grid borders
        if not (0 <= x < self.width and 0 <= y < self.height):
            return
            
        if self.start_pos is None:
            # Place start node
            self.start_pos = (x, y)
            self.draw()
        elif self.goal_pos is None:
            # Place goal node (must not overlap start node)
            if (x, y) != self.start_pos:
                self.goal_pos = (x, y)
                self.draw()
        else:
            # Drawing obstacles (both start and goal are already placed)
            if (x, y) != self.start_pos and (x, y) != self.goal_pos:
                self.is_drawing = True
                if event.button == 1:    # Left click: Draw obstacle
                    self.obstacles.add((x, y))
                    self.draw_mode = True
                elif event.button == 3:  # Right click: Erase obstacle
                    self.obstacles.discard((x, y))
                    self.draw_mode = False
                self.draw()

    def on_release(self, event):
        """Stops obstacle drawing when mouse is released."""
        self.is_drawing = False

    def on_drag(self, event):
        """Allows drag-to-draw/erase obstacles functionality."""
        if not self.is_drawing or event.inaxes is None:
            return
            
        x = int(round(event.xdata))
        y = int(round(event.ydata))
        
        if not (0 <= x < self.width and 0 <= y < self.height):
            return
            
        # Protect start/goal from being overwritten by obstacles
        if (x, y) == self.start_pos or (x, y) == self.goal_pos:
            return
            
        if self.draw_mode:
            self.obstacles.add((x, y))
        else:
            self.obstacles.discard((x, y))
            
        self.draw()

    def on_key(self, event):
        """Processes keyboard hotkeys."""
        if event.key == 'enter':
            # Submit only if both start and goal have been defined
            if self.start_pos and self.goal_pos:
                plt.close(self.fig)
            else:
                self.ax.set_title("ERROR: You must place both Start and Goal before running!", color='#f87171', fontsize=11, pad=10, fontweight='bold')
                self.fig.canvas.draw_idle()
        elif event.key.lower() == 'r':
            # Clear all selections
            self.start_pos = None
            self.goal_pos = None
            self.obstacles.clear()
            self.draw()

    def select(self):
        """Renders the setup interface and blocks execution until submission."""
        plt.ioff()  # Turn on interactive plotting mode
        self.fig, self.ax = plt.subplots(figsize=(8, 8), facecolor='#171717')
        self.fig.canvas.manager.set_window_title("Navigation System - Interactive Designer")
        
        # Initialize display matrix
        self.matrix = np.full((self.height, self.width, 3), self.COLOR_EMPTY)
        self.im = self.ax.imshow(self.matrix, origin='lower', interpolation='none')
        self._style_axes(self.ax, self.width, self.height)
        
        # Connect listeners to canvas events
        self.fig.canvas.mpl_connect('button_press_event', self.on_click)
        self.fig.canvas.mpl_connect('button_release_event', self.on_release)
        self.fig.canvas.mpl_connect('motion_notify_event', self.on_drag)
        self.fig.canvas.mpl_connect('key_press_event', self.on_key)
        
        self.draw()
        plt.tight_layout()
        
        # Block execution so python waits for user coordinates inputs
        plt.show(block=True)
        
        return self.start_pos, self.goal_pos, list(self.obstacles)


class PathfindingVisualizer:
    """
    Renders and animates the grid pathfinding processes of BFS and A* side-by-side.
    Provides live metric updates (nodes visited, path length) for performance comparison.
    """
    def __init__(self, grid, start_pos, goal_pos, obstacles):
        self.grid = grid
        self.start_pos = start_pos
        self.goal_pos = goal_pos
        self.obstacles = obstacles
        
        # Sleek Dark Mode Color Palette (RGB decimal values, 0.0 - 1.0)
        self.COLOR_EMPTY = [0.12, 0.12, 0.12]         # Dark charcoal grid cells
        self.COLOR_OBSTACLE = [0.32, 0.32, 0.32]      # Solid grey obstacles
        self.COLOR_START = [0.06, 0.725, 0.506]       # Emerald green start node
        self.COLOR_GOAL = [0.937, 0.267, 0.267]       # Coral red goal node
        self.COLOR_BFS_VISITED = [0.055, 0.647, 0.780] # Sky blue for BFS exploration
        self.COLOR_ASTAR_VISITED = [0.659, 0.361, 0.965] # Amethyst purple for A* exploration
        self.COLOR_PATH = [0.961, 0.620, 0.043]       # Amber gold for the final path

    def _style_axes(self, ax, width, height):
        """Applies premium grid lines, limits, and removes tick labels for aesthetics."""
        ax.set_xlim(-0.5, width - 0.5)
        ax.set_ylim(-0.5, height - 0.5)
        
        # Create minor ticks at boundary intervals to align cell grid lines perfectly
        ax.set_xticks(np.arange(-0.5, width, 1), minor=True)
        ax.set_yticks(np.arange(-0.5, height, 1), minor=True)
        
        # Subtle grid borders
        ax.grid(which='minor', color='#262626', linestyle='-', linewidth=1.5)
        
        # Hide standard labels for an educational look
        ax.tick_params(which='both', bottom=False, left=False, labelbottom=False, labelleft=False)
        
        # Apply dark borders around subplots
        for spine in ax.spines.values():
            spine.set_color('#444444')
            spine.set_linewidth(1.5)

    def animate(self, bfs_visited, bfs_path, astar_visited, astar_path, interval=50):
        """
        Runs a side-by-side comparative animation of BFS and A* algorithm traversals.
        """
        # Create comparison window with a dark background
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 7), facecolor='#171717')
        fig.canvas.manager.set_window_title("Navigation System - BFS vs A* Comparison")
        fig.suptitle("Pathfinding Algorithm Comparison\nBFS (Left) vs A* (Right)", color='white', fontsize=16, fontweight='bold')
        
        width = self.grid.width
        height = self.grid.height
        
        # Initialize color matrices for imshow
        bfs_matrix = np.full((height, width, 3), self.COLOR_EMPTY)
        astar_matrix = np.full((height, width, 3), self.COLOR_EMPTY)
        
        # Apply obstacles
        for ox, oy in self.obstacles:
            bfs_matrix[oy, ox] = self.COLOR_OBSTACLE
            astar_matrix[oy, ox] = self.COLOR_OBSTACLE
            
        # Draw start and goal nodes
        sx, sy = self.start_pos
        gx, gy = self.goal_pos
        
        bfs_matrix[sy, sx] = self.COLOR_START
        bfs_matrix[gy, gx] = self.COLOR_GOAL
        astar_matrix[sy, sx] = self.COLOR_START
        astar_matrix[gy, gx] = self.COLOR_GOAL
        
        # Plot initial matrices
        im1 = ax1.imshow(bfs_matrix, origin='lower', interpolation='none')
        ax1.set_title("Breadth-First Search (BFS)", color='#e5e5e5', fontsize=13, fontweight='semibold')
        self._style_axes(ax1, width, height)
        
        im2 = ax2.imshow(astar_matrix, origin='lower', interpolation='none')
        ax2.set_title("A* Search (Manhattan)", color='#e5e5e5', fontsize=13, fontweight='semibold')
        self._style_axes(ax2, width, height)
        
        # Create text display overlays inside plots for statistics
        stats_box_props = dict(boxstyle='round,pad=0.5', facecolor='#1e1e1e', edgecolor='#404040', alpha=0.95)
        bfs_text = ax1.text(0.03, 0.97, "", transform=ax1.transAxes, color='#e5e5e5', 
                            fontsize=10, verticalalignment='top', bbox=stats_box_props)
        astar_text = ax2.text(0.03, 0.97, "", transform=ax2.transAxes, color='#e5e5e5', 
                              fontsize=10, verticalalignment='top', bbox=stats_box_props)
        
        # Metrics setup
        num_bfs_visited = len(bfs_visited)
        num_astar_visited = len(astar_visited)
        max_visited_frames = max(num_bfs_visited, num_astar_visited)
        
        bfs_path_len = len(bfs_path) if bfs_path else 0
        astar_path_len = len(astar_path) if astar_path else 0
        max_path_frames = max(bfs_path_len, astar_path_len)
        
        # Frame timings calculation
        total_frames = max_visited_frames + max_path_frames + 20
        
        def update(frame):
            # --- BFS Update Logic ---
            if frame < num_bfs_visited:
                cx, cy = bfs_visited[frame]
                if (cx, cy) != self.start_pos and (cx, cy) != self.goal_pos:
                    bfs_matrix[cy, cx] = self.COLOR_BFS_VISITED
                bfs_text.set_text(f"Visited: {frame + 1}\nPath: Calculating...")
            elif frame < max_visited_frames:
                bfs_text.set_text(f"Visited: {num_bfs_visited}\nPath: Calculating...")
            else:
                path_frame = frame - max_visited_frames
                if bfs_path:
                    for px, py in bfs_path[:path_frame + 1]:
                        if (px, py) != self.start_pos and (px, py) != self.goal_pos:
                            bfs_matrix[py, px] = self.COLOR_PATH
                    bfs_text.set_text(f"Visited: {num_bfs_visited}\nPath Length: {bfs_path_len - 1}")
                else:
                    bfs_text.set_text(f"Visited: {num_bfs_visited}\nPath: No Path Found")
                    
            # --- A* Update Logic ---
            if frame < num_astar_visited:
                cx, cy = astar_visited[frame]
                if (cx, cy) != self.start_pos and (cx, cy) != self.goal_pos:
                    astar_matrix[cy, cx] = self.COLOR_ASTAR_VISITED
                astar_text.set_text(f"Visited: {frame + 1}\nPath: Calculating...")
            elif frame < max_visited_frames:
                astar_text.set_text(f"Visited: {num_astar_visited}\nPath: Calculating...")
            else:
                path_frame = frame - max_visited_frames
                if astar_path:
                    for px, py in astar_path[:path_frame + 1]:
                        if (px, py) != self.start_pos and (px, py) != self.goal_pos:
                            astar_matrix[py, px] = self.COLOR_PATH
                    astar_text.set_text(f"Visited: {num_astar_visited}\nPath Length: {astar_path_len - 1}")
                else:
                    astar_text.set_text(f"Visited: {num_astar_visited}\nPath: No Path Found")
                    
            im1.set_data(bfs_matrix)
            im2.set_data(astar_matrix)
            
            return im1, im2, bfs_text, astar_text
            
        ani = animation.FuncAnimation(fig, update, frames=total_frames, interval=interval, blit=True, repeat=False)
        
        plt.tight_layout()
        plt.show()
