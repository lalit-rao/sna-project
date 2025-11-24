"""
Interactive Demo for Edmonds-Karp Algorithm

This script provides an interactive demonstration of the maximum flow algorithm
with step-by-step visualization.
"""

from main import edmonds_karp
try:
    from visualize import visualize_graph, create_flow_comparison
    import matplotlib.pyplot as plt
    VISUALIZATION_AVAILABLE = True
except ImportError:
    VISUALIZATION_AVAILABLE = False
    print("Note: Install matplotlib and networkx for visualization support")
    print("Run: pip install -r requirements.txt")


def interactive_demo():
    """
    Run an interactive demonstration of the Edmonds-Karp algorithm.
    """
    print("\n" + "="*70)
    print("EDMONDS-KARP ALGORITHM - INTERACTIVE DEMONSTRATION")
    print("="*70)
    
    # Predefined graphs for demo
    graphs = {
        "1": {
            "name": "Simple Graph (4 nodes)",
            "graph": {
                0: {1: 10, 2: 10},
                1: {3: 10},
                2: {3: 10},
                3: {}
            },
            "source": 0,
            "sink": 3,
            "description": "Two parallel paths with equal capacity"
        },
        "2": {
            "name": "Complex Graph (6 nodes)",
            "graph": {
                0: {1: 16, 2: 13},
                1: {2: 10, 3: 12},
                2: {1: 4, 4: 14},
                3: {2: 9, 5: 20},
                4: {3: 7, 5: 4},
                5: {}
            },
            "source": 0,
            "sink": 5,
            "description": "Multiple paths with varying capacities and cross edges"
        },
        "3": {
            "name": "Bottleneck Graph (4 nodes)",
            "graph": {
                0: {1: 1000},
                1: {2: 1},
                2: {3: 1000},
                3: {}
            },
            "source": 0,
            "sink": 3,
            "description": "Demonstrates bottleneck effect (limited by edge 1->2)"
        },
        "4": {
            "name": "Parallel Paths (5 nodes)",
            "graph": {
                0: {1: 100, 2: 100, 3: 100},
                1: {4: 100},
                2: {4: 100},
                3: {4: 100},
                4: {}
            },
            "source": 0,
            "sink": 4,
            "description": "Three independent parallel paths"
        }
    }
    
    print("\nAvailable test graphs:")
    print("-" * 70)
    for key, value in graphs.items():
        print(f"{key}. {value['name']}")
        print(f"   {value['description']}")
        print()
    
    # Get user selection
    while True:
        choice = input("Select a graph (1-4) or 'q' to quit: ").strip()
        
        if choice.lower() == 'q':
            print("Exiting demo. Goodbye!")
            return
        
        if choice in graphs:
            break
        print("Invalid choice. Please select 1-4 or 'q' to quit.")
    
    selected = graphs[choice]
    graph = selected["graph"]
    source = selected["source"]
    sink = selected["sink"]
    
    print("\n" + "="*70)
    print(f"Running: {selected['name']}")
    print("="*70)
    print(f"Description: {selected['description']}")
    print(f"Source node: {source}")
    print(f"Sink node: {sink}")
    
    # Display graph structure
    print("\nGraph structure:")
    print("-" * 70)
    for node, neighbors in graph.items():
        if neighbors:
            edges = ", ".join([f"{v} (capacity: {c})" for v, c in neighbors.items()])
            print(f"  Node {node} -> {edges}")
        else:
            print(f"  Node {node} -> (sink, no outgoing edges)")
    
    # Ask for verbose mode
    print("\n" + "-"*70)
    verbose_input = input("Show detailed step-by-step execution? (y/n, default=y): ").strip().lower()
    verbose = verbose_input != 'n'
    
    # Run the algorithm
    print("\n" + "="*70)
    print("EXECUTING EDMONDS-KARP ALGORITHM")
    print("="*70)
    
    max_flow = edmonds_karp(graph, source, sink, verbose=verbose)
    
    print("\n" + "="*70)
    print(f"FINAL RESULT: Maximum Flow = {max_flow}")
    print("="*70)
    
    # Visualization
    if VISUALIZATION_AVAILABLE:
        print("\n" + "-"*70)
        viz_input = input("Generate visualizations? (y/n, default=y): ").strip().lower()
        
        if viz_input != 'n':
            print("\nGenerating visualizations...")
            
            # Original graph
            visualize_graph(graph, source, sink, 
                          f"{selected['name']} - Original Graph")
            plt.savefig(f'graph_{choice}_original.png', dpi=300, bbox_inches='tight')
            print(f"✓ Saved: graph_{choice}_original.png")
            
            # Comparison
            create_flow_comparison(graph, source, sink, max_flow)
            plt.savefig(f'graph_{choice}_comparison.png', dpi=300, bbox_inches='tight')
            print(f"✓ Saved: graph_{choice}_comparison.png")
            
            show_input = input("\nDisplay visualizations now? (y/n, default=y): ").strip().lower()
            if show_input != 'n':
                plt.show()
            else:
                print("Visualizations saved. You can view the PNG files later.")
    else:
        print("\n" + "-"*70)
        print("Install matplotlib and networkx to enable visualizations:")
        print("  pip install -r requirements.txt")
    
    # Ask to continue
    print("\n" + "="*70)
    continue_input = input("Try another graph? (y/n): ").strip().lower()
    if continue_input == 'y':
        interactive_demo()
    else:
        print("\nThank you for using the Edmonds-Karp demo!")
        print("="*70)


def custom_graph_demo():
    """
    Allow users to input their own custom graph.
    """
    print("\n" + "="*70)
    print("CUSTOM GRAPH INPUT")
    print("="*70)
    print("\nEnter your graph in the following format:")
    print("For each node, enter: node neighbor1:capacity1 neighbor2:capacity2 ...")
    print("Example: 0 1:10 2:5")
    print("Enter 'done' when finished.")
    print()
    
    graph = {}
    while True:
        line = input("Node edges (or 'done'): ").strip()
        if line.lower() == 'done':
            break
        
        parts = line.split()
        if len(parts) == 0:
            continue
        
        try:
            node = int(parts[0])
            graph[node] = {}
            
            for edge in parts[1:]:
                neighbor, capacity = edge.split(':')
                graph[node][int(neighbor)] = int(capacity)
        except Exception as e:
            print(f"Error parsing input: {e}")
            print("Please try again.")
    
    if not graph:
        print("No graph entered. Returning to main menu.")
        return
    
    try:
        source = int(input("\nEnter source node: ").strip())
        sink = int(input("Enter sink node: ").strip())
    except ValueError:
        print("Invalid node number. Returning to main menu.")
        return
    
    print("\n" + "="*70)
    max_flow = edmonds_karp(graph, source, sink, verbose=True)
    print("\n" + "="*70)
    print(f"FINAL RESULT: Maximum Flow = {max_flow}")
    print("="*70)


def main_menu():
    """
    Display main menu for the interactive demo.
    """
    print("\n" + "#"*70)
    print("#" + " "*68 + "#")
    print("#" + "  EDMONDS-KARP MAXIMUM FLOW ALGORITHM  ".center(68) + "#")
    print("#" + "  Interactive Demonstration  ".center(68) + "#")
    print("#" + " "*68 + "#")
    print("#"*70)
    
    while True:
        print("\n" + "="*70)
        print("MAIN MENU")
        print("="*70)
        print("1. Run demo with predefined graphs")
        print("2. Enter custom graph")
        print("3. Exit")
        print()
        
        choice = input("Select an option (1-3): ").strip()
        
        if choice == '1':
            interactive_demo()
        elif choice == '2':
            custom_graph_demo()
        elif choice == '3':
            print("\nThank you for using the Edmonds-Karp demonstration!")
            print("="*70)
            break
        else:
            print("Invalid choice. Please select 1-3.")


if __name__ == "__main__":
    main_menu()
