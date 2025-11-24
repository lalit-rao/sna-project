# Quick Start Guide

## Installation

1. **Clone or download the project**
   ```bash
   cd sna-project
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Quick Usage

### 1. Run the Basic Example
```bash
python main.py
```
This runs the algorithm on a predefined 6-node graph and shows step-by-step output.

### 2. Run All Tests
```bash
python test_edmonds_karp.py
```
Runs 8 comprehensive test cases to verify correctness.

### 3. Interactive Demo
```bash
python demo.py
```
Interactive mode with:
- 4 predefined example graphs
- Custom graph input option
- Automatic visualization

### 4. Generate Visualizations
```bash
python visualize.py
```
Creates a PNG visualization of the flow network.

## Understanding the Output

### Verbose Output Explained
```
Iteration 1:
  Augmenting path: 0 -> 1 -> 3 -> 5    # Path found by BFS
  Bottleneck capacity: 12               # Minimum capacity along path
  Current total flow: 12                # Cumulative flow so far
```

### Key Metrics
- **Augmenting Path**: Route from source to sink with available capacity
- **Bottleneck**: Smallest edge capacity in the path (limits flow)
- **Iterations**: Number of augmenting paths found
- **Maximum Flow**: Total flow from source to sink

## Modifying the Code

### Use Your Own Graph

Edit `main.py` and modify the graph dictionary:

```python
graph = {
    0: {1: 10, 2: 5},    # Node 0 connects to 1 (cap 10) and 2 (cap 5)
    1: {3: 15},          # Node 1 connects to 3 (cap 15)
    2: {3: 10},          # Node 2 connects to 3 (cap 10)
    3: {}                # Node 3 is the sink
}
source = 0
sink = 3
```

### Change Verbosity

```python
# Detailed output
max_flow = edmonds_karp(graph, source, sink, verbose=True)

# Quiet mode (only result)
max_flow = edmonds_karp(graph, source, sink, verbose=False)
```

## Common Issues

### Import Errors
If you see `ModuleNotFoundError: No module named 'matplotlib'`:
```bash
pip install -r requirements.txt
```

### Visualization Not Showing
- Make sure matplotlib is installed
- Check if running in an environment that supports GUI
- Visualizations are saved as PNG files even if display fails

## Next Steps

1. **Experiment**: Try the demo with different graphs
2. **Visualize**: Generate and study the visual representations
3. **Extend**: Add your own test cases in `test_edmonds_karp.py`
4. **Learn**: Read the detailed comments in `main.py`

## Need Help?

- Check `README.md` for detailed documentation
- Review the test cases in `test_edmonds_karp.py` for examples
- All functions have detailed docstrings explaining parameters and return values

---

**Happy Coding!** 🚀
