import os
import sys
import random

# Ensure the directory containing main.py is in Python's search path
project_root = os.path.dirname(os.path.abspath(__file__))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from utils.grid import Grid
from algorithms.bfs import bfs
from algorithms.astar import astar
from visualization.visualizer import InteractiveGridSelector, PathfindingVisualizer

def print_performance_summary(bfs_visited, bfs_path, astar_visited, astar_path):
    """
    Prints a clear, educational performance summary comparing BFS and A* details in the console.
    """
    print("\n" + "=" * 55)
    print("         PATHFINDING PERFORMANCE COMPARISON")
    print("=" * 55)
    
    # BFS Metrics
    bfs_nodes = len(bfs_visited)
    bfs_len = (len(bfs_path) - 1) if bfs_path else float('inf')
    print(f"Breadth-First Search (BFS):")
    print(f"  - Total Visited Nodes:  {bfs_nodes}")
    print(f"  - Shortest Path Length: {bfs_len if bfs_len != float('inf') else 'No Path Found'}")
    
    # A* Metrics
    astar_nodes = len(astar_visited)
    astar_len = (len(astar_path) - 1) if astar_path else float('inf')
    print(f"\nA* Search (Manhattan Heuristic):")
    print(f"  - Total Visited Nodes:  {astar_nodes}")
    print(f"  - Shortest Path Length: {astar_len if astar_len != float('inf') else 'No Path Found'}")
    
    # Comparison Analysis
    print("-" * 55)
    if bfs_path and astar_path:
        # Visited nodes reduction comparison
        saved_nodes = bfs_nodes - astar_nodes
        if saved_nodes > 0:
            reduction_pct = (saved_nodes / bfs_nodes) * 100
            print(f"Efficiency Gain: A* explored {saved_nodes} fewer nodes than BFS.")
            print(f"A* search space was {reduction_pct:.1f}% smaller.")
        elif saved_nodes < 0:
            increase_pct = (abs(saved_nodes) / bfs_nodes) * 100
            print(f"Efficiency Gain: BFS explored {abs(saved_nodes)} fewer nodes than A*.")
            print(f"BFS search space was {increase_pct:.1f}% smaller (can occur in simple paths).")
        else:
            print("Efficiency Gain: Both algorithms explored the exact same number of nodes.")
            
        # Path length validation
        if bfs_len == astar_len:
            print("Path Quality: Both algorithms successfully found the optimal shortest path.")
        else:
            print("Path Quality: Both found paths, but path lengths differed (check tie-breakers).")
    else:
        print("Outcome: Destination was unreachable on this grid.")
    print("=" * 55 + "\n")

def get_integer_input(prompt, default_val, min_val=1, max_val=100):
    """Helper to safely fetch numeric user input in console."""
    while True:
        user_in = input(f"{prompt} [Default: {default_val}]: ").strip()
        if not user_in:
            return default_val
        try:
            val = int(user_in)
            if min_val <= val <= max_val:
                return val
            print(f"Please enter an integer between {min_val} and {max_val}.")
        except ValueError:
            print("Invalid input. Please enter an integer.")

def main():
    print("=" * 55)
    print("        WELCOME TO THE NAVIGATION SYSTEM")
    print("          Educational Pathfinding Visualizer")
    print("=" * 55)
    
    # 1. Grid Size Customization (Console-based for flexibity)
    print("\n--- 1. GRID DIMENSIONS CONFIGURATION ---")
    width = get_integer_input("Enter grid width (columns)", 20, 5, 50)
    height = get_integer_input("Enter grid height (rows)", 20, 5, 50)
    
    # 2. Interactive Selector
    print("\n--- 2. GRAPHICAL SETUP ---")
    print("Opening the Interactive Grid Designer window...")
    print("Instructions inside the setup window:")
    print("  - 1st Click: Places the green START node")
    print("  - 2nd Click: Places the red GOAL node")
    # Using drag or click terms
    print("  - Left-Click and Drag: Draws grey obstacle walls")
    print("  - Right-Click and Drag: Erases obstacle walls")
    print("  - Press 'R' to reset grid configuration")
    print("  - Press ENTER inside window when finished to start search")
    
    selector = InteractiveGridSelector(width, height)
    start_pos, goal_pos, obstacles = selector.select()
    
    # Validate selection outcomes
    if not start_pos or not goal_pos:
        print("\n[Aborted] Setup window was closed without placing both start and goal nodes.")
        sys.exit(0)
        
    print(f"\nConfiguration Submitted successfully:")
    print(f"  - Start Coordinate: {start_pos}")
    print(f"  - Goal Coordinate:  {goal_pos}")
    print(f"  - Obstacles Count:  {len(obstacles)} cells")
    
    # 3. Initialize Grid Environment
    grid = Grid(width, height)
    for ox, oy in obstacles:
        grid.set_obstacle(ox, oy, True)
        
    # 4. Run Algorithms
    print("\nRunning pathfinding algorithms...")
    bfs_path, bfs_visited = bfs(grid, start_pos, goal_pos)
    astar_path, astar_visited = astar(grid, start_pos, goal_pos)
    
    # Print comparison metrics in stdout
    print_performance_summary(bfs_visited, bfs_path, astar_visited, astar_path)
    
    # 5. Comparative Visualizer Animation
    print("Launching Matplotlib comparative animation window...")
    print("Note: Close the Matplotlib window to exit the application.")
    
    total_steps = max(len(bfs_visited), len(astar_visited))
    if total_steps > 150:
        interval = 20
    elif total_steps > 50:
        interval = 40
    else:
        interval = 80
    import matplotlib.pyplot as plt

    plt.ioff()
    plt.close('all')    
    visualizer = PathfindingVisualizer(grid, start_pos, goal_pos, obstacles)
    visualizer.animate(bfs_visited, bfs_path, astar_visited, astar_path, interval=interval)

if __name__ == "__main__":
    main()
