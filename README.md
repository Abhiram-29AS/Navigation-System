# Navigation System - Pathfinding Visualizer

An educational grid-based navigation and pathfinding visualizer built from scratch in Python. This project compares **Breadth-First Search (BFS)** and **A\* Search** algorithms side-by-side to demonstrate the efficiency gains of heuristic-based search in shortest path computation.

---

## Project Overview

This application simulates pathfinding in a two-dimensional grid environment containing custom obstacles/walls. 

Instead of configuring coordinates in a text console, users design the grid environment **interactively** in a graphical setup window:
1. Choose grid dimensions in the terminal.
2. Left-click to place the starting node (Green).
3. Left-click to place the destination node (Red).
4. Left-click and drag to draw obstacle walls (Grey) / Right-click and drag to erase them.
5. Press `ENTER` to run both algorithms side-by-side!

---

## Core Algorithms Explained

### 1. Breadth-First Search (BFS)
* **Logic**: BFS explores the grid level-by-level, expanding outwards uniformly from the start node like a ripple in water. It visits all nodes at depth $d$ before moving to nodes at depth $d+1$.
* **Data Structure**: Uses a FIFO (First-In, First-Out) double-ended queue (`collections.deque`) to schedule node visits.
* **Optimality**: In an unweighted grid (where all step weights equal 1), BFS **guarantees** finding the shortest path because it expands nodes in order of increasing distance from the starting location.

### 2. A\* Search
* **Logic**: A\* optimizes pathfinding by directing the search towards the destination node using a heuristic function. At each step, it chooses the node that minimizes:
  $$f(n) = g(n) + h(n)$$
  * $g(n)$: The cost to reach node $n$ from the start node.
  * $h(n)$: The estimated cost from node $n$ to the goal.
* **Heuristic**: Uses **Manhattan Distance** ($|x_1 - x_2| + |y_1 - y_2|$) because grid movement is restricted to 4 directions (orthogonal).
* **Data Structure**: Uses a Priority Queue (`heapq`) to always retrieve the node with the lowest $f(n)$ value in $O(\log n)$ time.

---

## Complexity Comparison

| Metric | Breadth-First Search (BFS) | A\* Search (with Manhattan Heuristic) |
| :--- | :--- | :--- |
| **Worst-Case Time Complexity** | $O(V + E) = O(W \times H)$ | $O(V \log V) = O((W \times H) \log(W \times H))$ |
| **Worst-Case Space Complexity** | $O(V) = O(W \times H)$ | $O(V) = O(W \times H)$ |
| **Practical Performance** | Visits a large, radial subset of the grid (blind search). | Goal-oriented; visits significantly fewer nodes in practice. |
| **Guarantees Shortest Path?** | Yes (on unweighted grids). | Yes (if the heuristic is admissible and consistent). |

*Note: $W$ and $H$ represent grid width and height, respectively. $V$ represents the number of nodes (vertices), and $E$ represents the edges (connections between neighbors).*

---

## Visualization Guide

The visualizer uses a sleek dark theme. The color codes are defined as follows:

* **Background (Dark Charcoal)**: Unvisited grid cells.
* **Slate Grey**: Solid obstacle walls that block movement.
* **Emerald Green**: The user-defined start node.
* **Coral Red**: The user-defined goal node.
* **Sky Blue**: Visited nodes explored during the **BFS** traversal.
* **Amethyst Purple**: Visited nodes explored during the **A\*** traversal.
* **Amber Gold**: The final shortest path reconstructed from start to goal.

---

## How to Run the Project

### 1. Prerequisites
Ensure you have Python 3.8+ installed on your system.

### 2. Install Dependencies
Navigate into the `navigation_system` directory and install the required visualization libraries using `pip`:
```bash
pip install -r requirements.txt
```

### 3. Run the Program
Start the interactive command-line interface:
```bash
python main.py
```

### 4. Interactive Graphical Controls
1. Enter grid dimensions in the terminal (e.g., width 20, height 20).
2. The setup window opens automatically:
   - **Click 1**: Places the **Start Node** (Green).
   - **Click 2**: Places the **Goal Node** (Red).
   - **Left-Click & Drag**: Draws obstacle walls (Grey).
   - **Right-Click & Drag**: Erases obstacle walls.
   - **Key `R`**: Resets all placements on the grid.
   - **Key `ENTER`**: Submits the layout and launches search comparison.
3. Review the comparative metrics printed in the console.
4. Watch the side-by-side comparative animation showing search traversal and final paths.
5. Close the Matplotlib window to exit.

---

## Sample Console Output Example

When running a custom user configuration on a 20x20 grid:

```text
=======================================================
         PATHFINDING PERFORMANCE COMPARISON
=======================================================
Breadth-First Search (BFS):
  - Total Visited Nodes:  232
  - Shortest Path Length: 22

A* Search (Manhattan Heuristic):
  - Total Visited Nodes:  118
  - Shortest Path Length: 22
-------------------------------------------------------
Efficiency Gain: A* explored 114 fewer nodes than BFS.
A* search space was 49.1% smaller.
Path Quality: Both algorithms successfully found the optimal shortest path.
=======================================================
```
