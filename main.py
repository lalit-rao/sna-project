from collections import deque


def bfs(residual_graph, s, t, parent):
    """
    Breadth-First Search to find the shortest augmenting path.
    
    This function performs BFS on the residual graph to find a path from source
    to sink where all edges have available capacity (capacity > 0).
    
    Args:
        residual_graph (dict): The residual graph with current capacities
        s (int): Source node
        t (int): Sink node (target)
        parent (dict): Dictionary to store the path (modified in-place)
    
    Returns:
        bool: True if there is a path from s to t with available capacity, False otherwise
    """
    visited = set()  # Track visited nodes to avoid cycles
    queue = deque([s])  # Initialize queue with source node
    visited.add(s)
    parent[s] = -1  # Source has no parent

    while queue:
        u = queue.popleft()  # Get the next node to explore

        # Explore all neighbors of current node
        for v, capacity in residual_graph[u].items():
            # Only visit unvisited nodes with available capacity
            if v not in visited and capacity > 0:
                queue.append(v)  # Add to queue for exploration
                visited.add(v)  # Mark as visited
                parent[v] = u  # Track the path by storing parent
                
                if v == t:  # Found a path to the sink
                    return True
    
    # No path found from source to sink
    return False


def edmonds_karp(graph, source, sink, verbose=False):
    """
    Computes the maximum flow from source to sink using the Edmonds-Karp algorithm.
    
    The Edmonds-Karp algorithm is an implementation of the Ford-Fulkerson method
    that uses BFS to find augmenting paths. It guarantees O(V*E^2) time complexity.
    
    Args:
        graph (dict): Adjacency list where graph[u][v] is the capacity from u to v
        source (int): The source node
        sink (int): The sink node
        verbose (bool): If True, prints detailed information about each iteration
    
    Returns:
        int: The maximum flow value from source to sink
    """
    # Validate input
    if source not in graph:
        raise ValueError(f"Source node {source} not found in graph")
    if sink not in graph:
        raise ValueError(f"Sink node {sink} not found in graph")
    if source == sink:
        raise ValueError("Source and sink cannot be the same node")
    
    # Create a deep copy of the graph as the residual graph
    # This preserves the original graph and allows us to track remaining capacities
    residual_graph = {u: dict(v) for u, v in graph.items()}
    
    # Ensure all nodes exist in residual graph (even if they have no outgoing edges)
    all_nodes = set(graph.keys())
    for neighbors in graph.values():
        all_nodes.update(neighbors.keys())
    for node in all_nodes:
        if node not in residual_graph:
            residual_graph[node] = {}

    parent = {}  # Dictionary to store the augmenting path
    max_flow = 0  # Initialize total flow to 0
    iteration = 0  # Track number of iterations

    # Continue while there exists an augmenting path from source to sink
    while bfs(residual_graph, source, sink, parent):
        iteration += 1
        
        # Find the minimum residual capacity (bottleneck) along the augmenting path
        # This determines how much flow we can push through this path
        path_flow = float("inf")
        v = sink
        path = []  # Store the path for verbose output
        
        # Traverse the path backwards from sink to source
        while v != source:
            u = parent[v]
            path.append((u, v))
            # The bottleneck is the minimum capacity along the path
            path_flow = min(path_flow, residual_graph[u][v])
            v = u
        
        path.reverse()  # Reverse to show path from source to sink
        
        if verbose:
            print(f"\nIteration {iteration}:")
            print(f"  Augmenting path: {' -> '.join([str(u) for u, _ in path] + [str(sink)])}")
            print(f"  Bottleneck capacity: {path_flow}")
        
        # Update residual capacities along the augmenting path
        v = sink
        while v != source:
            u = parent[v]
            # Decrease capacity on the forward edge
            residual_graph[u][v] -= path_flow
            # Increase capacity on the reverse edge (for flow cancellation)
            residual_graph[v].setdefault(u, 0)
            residual_graph[v][u] += path_flow
            v = u
        
        # Add the path flow to total flow
        max_flow += path_flow
        
        if verbose:
            print(f"  Current total flow: {max_flow}")

    if verbose:
        print(f"\n{'='*50}")
        print(f"Maximum flow from {source} to {sink}: {max_flow}")
        print(f"Total iterations: {iteration}")
    
    return max_flow


# -------------------------------
# Example Usage
# -------------------------------
if __name__ == "__main__":
    # Graph represented as adjacency list
    # Format: {node: {neighbor: capacity}}
    graph = {
        0: {1: 16, 2: 13},
        1: {2: 10, 3: 12},
        2: {1: 4, 4: 14},
        3: {2: 9, 5: 20},
        4: {3: 7, 5: 4},
        5: {}
    }

    source = 0
    sink = 5

    print("="*50)
    print("EDMONDS-KARP MAXIMUM FLOW ALGORITHM")
    print("="*50)
    print(f"\nGraph Structure:")
    for node, neighbors in graph.items():
        if neighbors:
            print(f"  Node {node}: {neighbors}")
        else:
            print(f"  Node {node}: (sink - no outgoing edges)")
    
    print(f"\nSource: {source}")
    print(f"Sink: {sink}")
    
    # Run the algorithm with verbose output
    max_flow_value = edmonds_karp(graph, source, sink, verbose=True)
    
    print(f"\n{'='*50}")
    print(f"RESULT: Maximum Flow = {max_flow_value}")
    print(f"{'='*50}")
