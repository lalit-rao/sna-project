# Maximum Flow Problem - Edmonds-Karp Algorithm

## Overview
This project implements the **Edmonds-Karp algorithm** to solve the maximum flow problem in a flow network. The Edmonds-Karp algorithm is a specific implementation of the Ford-Fulkerson method that uses Breadth-First Search (BFS) to find augmenting paths.

## ✨ Features
- ✅ Complete Edmonds-Karp algorithm implementation
- ✅ Detailed step-by-step execution output
- ✅ Graph visualization with matplotlib and networkx
- ✅ Comprehensive test suite with 8 test cases
- ✅ Interactive demo mode
- ✅ Input validation and error handling
- ✅ Extensive documentation and comments

## What is the Maximum Flow Problem?
The maximum flow problem involves finding the maximum amount of flow that can be sent from a source node to a sink node in a directed graph, where each edge has a capacity constraint. This is a fundamental problem in network optimization with applications in:
- Transportation networks
- Computer networks
- Bipartite matching
- Supply chain optimization
- Telecommunications

## Algorithm Details

### Edmonds-Karp Algorithm
The Edmonds-Karp algorithm is an implementation of the Ford-Fulkerson method with the following key characteristics:
- **Time Complexity**: O(V × E²) where V is the number of vertices and E is the number of edges
- **Space Complexity**: O(V + E)
- **Key Feature**: Uses BFS to find the shortest augmenting path in terms of the number of edges

### How It Works
1. **Initialization**: Create a residual graph from the original graph
2. **Find Augmenting Path**: Use BFS to find a path from source to sink with available capacity
3. **Calculate Bottleneck**: Find the minimum capacity along the augmenting path
4. **Update Residual Graph**: 
   - Decrease capacity on forward edges
   - Increase capacity on reverse edges (to allow flow cancellation)
5. **Repeat**: Continue until no more augmenting paths exist
6. **Return**: The sum of all path flows is the maximum flow

## Code Structure

### Functions

#### `bfs(residual_graph, s, t, parent)`
Performs Breadth-First Search to find an augmenting path from source to sink.

**Parameters:**
- `residual_graph`: The current residual graph with available capacities
- `s`: Source node
- `t`: Sink node (target)
- `parent`: Dictionary to store the path (modified in-place)

**Returns:**
- `True` if a path from source to sink exists, `False` otherwise

**Algorithm:**
1. Initialize a queue with the source node
2. Mark source as visited
3. For each node, explore unvisited neighbors with available capacity
4. Track parent relationships to reconstruct the path
5. Return `True` when sink is reached

#### `edmonds_karp(graph, source, sink)`
Computes the maximum flow from source to sink using the Edmonds-Karp algorithm.

**Parameters:**
- `graph`: Adjacency list representation where `graph[u][v]` is the capacity from node `u` to node `v`
- `source`: The source node
- `sink`: The sink node

**Returns:**
- Maximum flow value (integer)

**Algorithm:**
1. Create a residual graph (deep copy of the input graph)
2. While an augmenting path exists (found by BFS):
   - Find the bottleneck (minimum capacity) along the path
   - Update residual capacities:
     - Subtract flow from forward edges
     - Add flow to reverse edges
   - Add bottleneck to total flow
3. Return the accumulated maximum flow

## Example Usage

The provided example demonstrates a flow network with 6 nodes (0-5):

```
Graph Structure:
    0 (source)
   / \
  16  13
 /     \
1 ----> 2
|  10   |
12      14
|       |
v       v
3 ----> 4
 \  7  /
  20  4
   \ /
    5 (sink)
```

### Running the Code

#### Basic Usage
Run the main algorithm:
```bash
python main.py
```

**Expected Output:**
```
==================================================
EDMONDS-KARP MAXIMUM FLOW ALGORITHM
==================================================

Graph Structure:
  Node 0: {1: 16, 2: 13}
  Node 1: {2: 10, 3: 12}
  Node 2: {1: 4, 4: 14}
  Node 3: {2: 9, 5: 20}
  Node 4: {3: 7, 5: 4}
  Node 5: (sink - no outgoing edges)

Source: 0
Sink: 5

Iteration 1:
  Augmenting path: 0 -> 1 -> 3 -> 5
  Bottleneck capacity: 12
  Current total flow: 12

[Additional iterations...]

==================================================
Maximum flow from 0 to 5: 23
Total iterations: 4
==================================================
RESULT: Maximum Flow = 23
==================================================
```

#### Interactive Demo
Run the interactive demonstration with multiple graph examples:
```bash
python demo.py
```

Features:
- Choose from 4 predefined graphs
- Enter custom graphs
- Step-by-step execution
- Automatic visualization generation

#### Run Tests
Execute the comprehensive test suite:
```bash
python test_edmonds_karp.py
```

This runs 8 different test cases including:
- Simple graphs
- Complex graphs
- Bottleneck scenarios
- Disconnected graphs
- Bipartite matching
- Parallel paths

#### Generate Visualizations
Create graph visualizations:
```bash
python visualize.py
```

This generates a PNG file showing the flow network with:
- Color-coded nodes (source, sink, intermediate)
- Edge capacities
- Professional layout

#### Interactive Jupyter Notebook
For an educational walkthrough:
```bash
jupyter notebook tutorial.ipynb
```

Features:
- Step-by-step explanations
- Interactive code cells
- Multiple examples
- Visualization demonstrations
- Practical applications

## Graph Representation

The graph is represented as an adjacency list using nested dictionaries:

```python
graph = {
    0: {1: 16, 2: 13},  # Node 0 connects to node 1 (capacity 16) and node 2 (capacity 13)
    1: {2: 10, 3: 12},  # Node 1 connects to node 2 (capacity 10) and node 3 (capacity 12)
    2: {1: 4, 4: 14},   # Node 2 connects to node 1 (capacity 4) and node 4 (capacity 14)
    3: {2: 9, 5: 20},   # Node 3 connects to node 2 (capacity 9) and node 5 (capacity 20)
    4: {3: 7, 5: 4},    # Node 4 connects to node 3 (capacity 7) and node 5 (capacity 4)
    5: {}               # Node 5 (sink) has no outgoing edges
}
```

## Key Concepts

### Residual Graph
A residual graph represents the remaining capacity in the network after flow has been sent. It includes:
- **Forward edges**: Original edges with reduced capacity
- **Reverse edges**: Allow flow to be "undone" if a better path is found

### Augmenting Path
A path from source to sink in the residual graph where all edges have positive capacity. The minimum capacity along this path determines how much flow can be added.

### Bottleneck
The minimum capacity along an augmenting path, which determines the maximum flow that can be sent through that path.

## Advantages of Edmonds-Karp
1. **Polynomial Time**: Guaranteed O(V × E²) complexity, unlike the general Ford-Fulkerson which can be exponential
2. **Simplicity**: Easy to implement and understand
3. **Correctness**: Always finds the maximum flow
4. **Shortest Paths**: BFS ensures shortest augmenting paths, preventing pathological cases

## Requirements

- Python 3.x
- matplotlib >= 3.5.0 (for visualization)
- networkx >= 2.6.0 (for graph visualization)

Install dependencies:
```bash
pip install -r requirements.txt
```

## Project Structure

```
sna-project/
├── main.py                    # Core Edmonds-Karp implementation
├── visualize.py               # Graph visualization module
├── test_edmonds_karp.py       # Comprehensive test suite
├── demo.py                    # Interactive demonstration
├── tutorial.ipynb             # Jupyter notebook tutorial
├── requirements.txt           # Python dependencies
├── QUICKSTART.md              # Quick start guide
├── .gitignore                 # Git ignore file
└── README.md                  # This file
```

## Applications

This implementation can be used for:
- Network flow optimization
- Bipartite matching problems
- Image segmentation
- Airline scheduling
- Project selection problems
- Circulation-demand problems

## Testing Your Own Graph

To test with a different graph, modify the `graph` dictionary in the `__main__` block of `main.py`:

```python
graph = {
    # Your graph structure here
    # Format: node: {neighbor: capacity, ...}
}
source = 0  # Your source node
sink = 5    # Your sink node
```

Alternatively, use the interactive demo (`demo.py`) which allows you to:
1. Select from predefined examples
2. Enter a custom graph interactively

## Example Outputs

### Console Output with Verbose Mode
```
Iteration 1:
  Augmenting path: 0 -> 1 -> 3 -> 5
  Bottleneck capacity: 12
  Current total flow: 12

Iteration 2:
  Augmenting path: 0 -> 2 -> 4 -> 5
  Bottleneck capacity: 4
  Current total flow: 16
```

### Visualization Examples
The project generates professional visualizations:
- **Original Graph**: Shows all edges with capacities
- **Residual Graph**: Shows remaining capacities after each iteration
- **Comparison View**: Side-by-side original vs. result

![Flow Network Visualization](flow_network.png)
*Example: Visualization showing source (green), sink (pink), and intermediate nodes (blue)*

## References

- Edmonds, J.; Karp, R. M. (1972). "Theoretical improvements in algorithmic efficiency for network flow problems"
- Cormen, Thomas H.; Leiserson, Charles E.; Rivest, Ronald L.; Stein, Clifford (2009). Introduction to Algorithms (3rd ed.)

## Author

Created as part of a Social Network Analysis (SNA) project assignment.

## License

This project is for educational purposes.
