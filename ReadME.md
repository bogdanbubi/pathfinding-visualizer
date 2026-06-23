# Pathfinding Visualizer (A* Algorithm)

A Python-based Pathfinding Visualizer that demonstrates how pathfinding algorithms work in real time using a grid system.

Built with Python and Pygame.

---

## Features

- Interactive grid system
- Place start and end nodes with mouse clicks
- Add barriers (walls)
- Visualize A* pathfinding algorithm
- Real-time animation of explored nodes
- Reset functionality

---

## Algorithms Implemented

- A* Search Algorithm (main)
- (optional upgrade: BFS / DFS can be added)

---

## Controls

- **Left Mouse Click** → Place start, end, and barriers  
- **SPACE** → Start pathfinding algorithm  
- **C** → Reset grid  

---

## Technologies Used

- Python
- Pygame

---

## Installation

```bash```
pip install pygame

---

## How it works

The project represents the screen as a grid of nodes (cells). Each node can be:
- a start node (orange)
- an end node (turqouise)
- a barrier (wall) (black)
- a normal walkable cell (purple)

When the algorithm starts, the A* search is used to find the shortest path between the start and end nodes.

---

### Step-by-step process:

1. The grid is created as a 2D matrix of nodes.
2. Each node stores its position and neighbors.
3. When SPACE is pressed:
   - All neighbors are updated (excluding walls)
   - The A* algorithm starts searching from the start node
4. The algorithm evaluates nodes using:
   - **g-score** → distance from start
   - **f-score** → estimated distance to end (heuristic)
5. Nodes are explored step by step and visually updated in real time.
6. When the end node is reached, the shortest path is reconstructed and displayed.

---

### Heuristic used:
Manhattan distance:
`|x1 - x2| + |y1 - y2|`

This ensures fast and efficient pathfinding on a grid without diagonal movement.