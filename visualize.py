"""
Graph Visualization Module for Edmonds-Karp Algorithm

This module provides functions to visualize flow networks using matplotlib and networkx.
"""

import matplotlib.pyplot as plt
import networkx as nx
from matplotlib.patches import FancyBboxPatch


def visualize_graph(graph, source, sink, title="Flow Network", max_flow=None):
    """
    Visualize a flow network using networkx and matplotlib.
    
    Args:
        graph (dict): The graph in adjacency list format
        source (int): The source node
        sink (int): The sink node
        title (str): Title for the plot
        max_flow (int, optional): Maximum flow value to display
    """
    # Create a directed graph
    G = nx.DiGraph()
    
    # Add edges with capacities
    for u in graph:
        for v, capacity in graph[u].items():
            if capacity > 0:  # Only add edges with positive capacity
                G.add_edge(u, v, capacity=capacity)
    
    # Set up the plot
    plt.figure(figsize=(12, 8))
    
    # Use a hierarchical layout for better visualization
    pos = nx.spring_layout(G, k=2, iterations=50, seed=42)
    
    # Try to position source on left and sink on right
    if source in pos and sink in pos:
        # Adjust positions to make source leftmost and sink rightmost
        x_coords = [pos[node][0] for node in pos]
        y_coords = [pos[node][1] for node in pos]
        
        # Normalize positions
        x_min, x_max = min(x_coords), max(x_coords)
        y_min, y_max = min(y_coords), max(y_coords)
        
        for node in pos:
            if node == source:
                pos[node] = (x_min - 0.5, (y_min + y_max) / 2)
            elif node == sink:
                pos[node] = (x_max + 0.5, (y_min + y_max) / 2)
    
    # Define colors for different node types
    node_colors = []
    for node in G.nodes():
        if node == source:
            node_colors.append('#90EE90')  # Light green for source
        elif node == sink:
            node_colors.append('#FFB6C1')  # Light pink for sink
        else:
            node_colors.append('#87CEEB')  # Sky blue for intermediate nodes
    
    # Draw nodes
    nx.draw_networkx_nodes(G, pos, node_color=node_colors, 
                          node_size=1500, alpha=0.9, 
                          edgecolors='black', linewidths=2)
    
    # Draw node labels
    nx.draw_networkx_labels(G, pos, font_size=16, font_weight='bold')
    
    # Draw edges
    nx.draw_networkx_edges(G, pos, edge_color='gray', 
                          arrows=True, arrowsize=20, 
                          arrowstyle='->', width=2,
                          connectionstyle='arc3,rad=0.1')
    
    # Draw edge labels (capacities)
    edge_labels = nx.get_edge_attributes(G, 'capacity')
    nx.draw_networkx_edge_labels(G, pos, edge_labels, 
                                 font_size=12, font_weight='bold',
                                 bbox=dict(boxstyle='round,pad=0.3', 
                                         facecolor='yellow', alpha=0.7))
    
    # Add title
    plt.title(title, fontsize=18, fontweight='bold', pad=20)
    
    # Add legend
    legend_elements = [
        plt.Line2D([0], [0], marker='o', color='w', 
                  markerfacecolor='#90EE90', markersize=15, 
                  label=f'Source ({source})', markeredgecolor='black', markeredgewidth=2),
        plt.Line2D([0], [0], marker='o', color='w', 
                  markerfacecolor='#FFB6C1', markersize=15, 
                  label=f'Sink ({sink})', markeredgecolor='black', markeredgewidth=2),
        plt.Line2D([0], [0], marker='o', color='w', 
                  markerfacecolor='#87CEEB', markersize=15, 
                  label='Intermediate Node', markeredgecolor='black', markeredgewidth=2)
    ]
    plt.legend(handles=legend_elements, loc='upper left', fontsize=10)
    
    # Add max flow info if provided
    if max_flow is not None:
        plt.text(0.5, 0.95, f'Maximum Flow: {max_flow}', 
                transform=plt.gcf().transFigure, 
                fontsize=14, fontweight='bold',
                ha='center', 
                bbox=dict(boxstyle='round,pad=0.5', facecolor='lightgreen', alpha=0.8))
    
    plt.axis('off')
    plt.tight_layout()
    return plt


def visualize_residual_graph(original_graph, residual_graph, source, sink, iteration, path_flow=None):
    """
    Visualize the residual graph showing remaining capacities.
    
    Args:
        original_graph (dict): The original graph
        residual_graph (dict): The current residual graph
        source (int): The source node
        sink (int): The sink node
        iteration (int): Current iteration number
        path_flow (int, optional): Flow added in this iteration
    """
    G = nx.DiGraph()
    
    # Add all nodes
    all_nodes = set(original_graph.keys())
    for neighbors in original_graph.values():
        all_nodes.update(neighbors.keys())
    G.add_nodes_from(all_nodes)
    
    # Add edges from residual graph
    for u in residual_graph:
        for v, capacity in residual_graph[u].items():
            if capacity > 0:
                G.add_edge(u, v, capacity=capacity)
    
    plt.figure(figsize=(12, 8))
    pos = nx.spring_layout(G, k=2, iterations=50, seed=42)
    
    # Adjust source and sink positions
    if source in pos and sink in pos:
        x_coords = [pos[node][0] for node in pos]
        y_coords = [pos[node][1] for node in pos]
        x_min, x_max = min(x_coords), max(x_coords)
        y_min, y_max = min(y_coords), max(y_coords)
        
        for node in pos:
            if node == source:
                pos[node] = (x_min - 0.5, (y_min + y_max) / 2)
            elif node == sink:
                pos[node] = (x_max + 0.5, (y_min + y_max) / 2)
    
    # Color nodes
    node_colors = []
    for node in G.nodes():
        if node == source:
            node_colors.append('#90EE90')
        elif node == sink:
            node_colors.append('#FFB6C1')
        else:
            node_colors.append('#87CEEB')
    
    nx.draw_networkx_nodes(G, pos, node_color=node_colors, 
                          node_size=1500, alpha=0.9,
                          edgecolors='black', linewidths=2)
    nx.draw_networkx_labels(G, pos, font_size=16, font_weight='bold')
    
    # Separate forward and backward edges
    forward_edges = []
    backward_edges = []
    
    for u, v in G.edges():
        # Check if this edge was in the original graph
        if u in original_graph and v in original_graph[u]:
            forward_edges.append((u, v))
        else:
            backward_edges.append((u, v))
    
    # Draw forward edges in black
    if forward_edges:
        nx.draw_networkx_edges(G, pos, edgelist=forward_edges, 
                              edge_color='black', arrows=True, 
                              arrowsize=20, arrowstyle='->', width=2,
                              connectionstyle='arc3,rad=0.1')
    
    # Draw backward edges (residual) in red with dashed style
    if backward_edges:
        nx.draw_networkx_edges(G, pos, edgelist=backward_edges, 
                              edge_color='red', arrows=True, 
                              arrowsize=20, arrowstyle='->', width=2,
                              style='dashed',
                              connectionstyle='arc3,rad=0.1')
    
    # Draw edge labels
    edge_labels = nx.get_edge_attributes(G, 'capacity')
    nx.draw_networkx_edge_labels(G, pos, edge_labels, 
                                 font_size=12, font_weight='bold',
                                 bbox=dict(boxstyle='round,pad=0.3', 
                                         facecolor='lightyellow', alpha=0.7))
    
    title = f'Residual Graph - After Iteration {iteration}'
    if path_flow:
        title += f' (Flow added: {path_flow})'
    plt.title(title, fontsize=18, fontweight='bold', pad=20)
    
    plt.axis('off')
    plt.tight_layout()
    return plt


def create_flow_comparison(original_graph, source, sink, max_flow):
    """
    Create a side-by-side comparison of the original graph and the result.
    
    Args:
        original_graph (dict): The original graph
        source (int): The source node
        sink (int): The sink node
        max_flow (int): The maximum flow value
    """
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(20, 8))
    
    # Create directed graph
    G = nx.DiGraph()
    for u in original_graph:
        for v, capacity in original_graph[u].items():
            if capacity > 0:
                G.add_edge(u, v, capacity=capacity)
    
    pos = nx.spring_layout(G, k=2, iterations=50, seed=42)
    
    # Adjust positions
    if source in pos and sink in pos:
        x_coords = [pos[node][0] for node in pos]
        y_coords = [pos[node][1] for node in pos]
        x_min, x_max = min(x_coords), max(x_coords)
        y_min, y_max = min(y_coords), max(y_coords)
        
        for node in pos:
            if node == source:
                pos[node] = (x_min - 0.5, (y_min + y_max) / 2)
            elif node == sink:
                pos[node] = (x_max + 0.5, (y_min + y_max) / 2)
    
    # Color nodes
    node_colors = []
    for node in G.nodes():
        if node == source:
            node_colors.append('#90EE90')
        elif node == sink:
            node_colors.append('#FFB6C1')
        else:
            node_colors.append('#87CEEB')
    
    # Plot 1: Original Graph
    plt.sca(ax1)
    nx.draw_networkx_nodes(G, pos, node_color=node_colors, 
                          node_size=1500, alpha=0.9,
                          edgecolors='black', linewidths=2, ax=ax1)
    nx.draw_networkx_labels(G, pos, font_size=16, font_weight='bold', ax=ax1)
    nx.draw_networkx_edges(G, pos, edge_color='gray', 
                          arrows=True, arrowsize=20, 
                          arrowstyle='->', width=2,
                          connectionstyle='arc3,rad=0.1', ax=ax1)
    edge_labels = nx.get_edge_attributes(G, 'capacity')
    nx.draw_networkx_edge_labels(G, pos, edge_labels, 
                                 font_size=12, font_weight='bold',
                                 bbox=dict(boxstyle='round,pad=0.3', 
                                         facecolor='yellow', alpha=0.7), ax=ax1)
    ax1.set_title('Original Graph (Capacities)', fontsize=16, fontweight='bold')
    ax1.axis('off')
    
    # Plot 2: Result
    plt.sca(ax2)
    nx.draw_networkx_nodes(G, pos, node_color=node_colors, 
                          node_size=1500, alpha=0.9,
                          edgecolors='black', linewidths=2, ax=ax2)
    nx.draw_networkx_labels(G, pos, font_size=16, font_weight='bold', ax=ax2)
    nx.draw_networkx_edges(G, pos, edge_color='green', 
                          arrows=True, arrowsize=20, 
                          arrowstyle='->', width=3,
                          connectionstyle='arc3,rad=0.1', ax=ax2)
    
    # Add max flow as text
    ax2.text(0.5, 0.95, f'Maximum Flow: {max_flow}', 
            transform=ax2.transAxes, 
            fontsize=16, fontweight='bold',
            ha='center', 
            bbox=dict(boxstyle='round,pad=0.5', facecolor='lightgreen', alpha=0.8))
    ax2.set_title('Maximum Flow Result', fontsize=16, fontweight='bold')
    ax2.axis('off')
    
    plt.tight_layout()
    return fig


if __name__ == "__main__":
    # Example usage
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
    
    # Visualize the original graph
    visualize_graph(graph, source, sink, "Flow Network - Original Graph")
    plt.savefig('flow_network.png', dpi=300, bbox_inches='tight')
    print("Saved: flow_network.png")
    
    plt.show()
