"""
Test Cases for Edmonds-Karp Maximum Flow Algorithm

This module contains various test cases to verify the correctness of the implementation.
"""

from main import edmonds_karp


def test_simple_graph():
    """Test with a simple 4-node graph"""
    print("\n" + "="*60)
    print("TEST 1: Simple 4-Node Graph")
    print("="*60)
    
    graph = {
        0: {1: 10, 2: 10},
        1: {3: 10},
        2: {3: 10},
        3: {}
    }
    
    expected = 20
    result = edmonds_karp(graph, 0, 3, verbose=True)
    
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"✓ Test passed! Maximum flow = {result}")
    return result == expected


def test_single_path():
    """Test with a single path from source to sink"""
    print("\n" + "="*60)
    print("TEST 2: Single Path Graph")
    print("="*60)
    
    graph = {
        0: {1: 5},
        1: {2: 10},
        2: {3: 3},
        3: {}
    }
    
    expected = 3  # Bottleneck is 3
    result = edmonds_karp(graph, 0, 3, verbose=True)
    
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"✓ Test passed! Maximum flow = {result}")
    return result == expected


def test_complex_graph():
    """Test with the example graph from main.py"""
    print("\n" + "="*60)
    print("TEST 3: Complex 6-Node Graph (From Main Example)")
    print("="*60)
    
    graph = {
        0: {1: 16, 2: 13},
        1: {2: 10, 3: 12},
        2: {1: 4, 4: 14},
        3: {2: 9, 5: 20},
        4: {3: 7, 5: 4},
        5: {}
    }
    
    expected = 23
    result = edmonds_karp(graph, 0, 5, verbose=True)
    
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"✓ Test passed! Maximum flow = {result}")
    return result == expected


def test_no_path():
    """Test with disconnected graph (no path from source to sink)"""
    print("\n" + "="*60)
    print("TEST 4: Disconnected Graph (No Path)")
    print("="*60)
    
    graph = {
        0: {1: 10},
        1: {},
        2: {3: 10},
        3: {}
    }
    
    expected = 0
    result = edmonds_karp(graph, 0, 3, verbose=True)
    
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"✓ Test passed! Maximum flow = {result} (no path exists)")
    return result == expected


def test_parallel_edges():
    """Test with parallel paths of different capacities"""
    print("\n" + "="*60)
    print("TEST 5: Parallel Paths")
    print("="*60)
    
    graph = {
        0: {1: 100, 2: 100, 3: 100},
        1: {4: 100},
        2: {4: 100},
        3: {4: 100},
        4: {}
    }
    
    expected = 300
    result = edmonds_karp(graph, 0, 4, verbose=True)
    
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"✓ Test passed! Maximum flow = {result}")
    return result == expected


def test_bottleneck():
    """Test graph with a clear bottleneck"""
    print("\n" + "="*60)
    print("TEST 6: Bottleneck Graph")
    print("="*60)
    
    graph = {
        0: {1: 1000},
        1: {2: 1},  # Bottleneck
        2: {3: 1000},
        3: {}
    }
    
    expected = 1  # Limited by the bottleneck
    result = edmonds_karp(graph, 0, 3, verbose=True)
    
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"✓ Test passed! Maximum flow = {result} (limited by bottleneck)")
    return result == expected


def test_bipartite_matching():
    """Test bipartite matching problem converted to max flow"""
    print("\n" + "="*60)
    print("TEST 7: Bipartite Matching (Max Flow Application)")
    print("="*60)
    
    # Source (0) connects to set A (1,2,3)
    # Set A connects to set B (4,5,6)
    # Set B connects to sink (7)
    graph = {
        0: {1: 1, 2: 1, 3: 1},  # Source to left side
        1: {4: 1, 5: 1},         # Connections
        2: {5: 1, 6: 1},
        3: {4: 1, 6: 1},
        4: {7: 1},               # Right side to sink
        5: {7: 1},
        6: {7: 1},
        7: {}
    }
    
    expected = 3  # Perfect matching
    result = edmonds_karp(graph, 0, 7, verbose=True)
    
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"✓ Test passed! Maximum matching = {result}")
    return result == expected


def test_zero_capacity():
    """Test graph with some zero capacity edges"""
    print("\n" + "="*60)
    print("TEST 8: Graph with Zero Capacity Edges")
    print("="*60)
    
    graph = {
        0: {1: 10, 2: 0},  # Edge 0->2 has zero capacity
        1: {3: 10},
        2: {3: 10},
        3: {}
    }
    
    expected = 10  # Only path through 1
    result = edmonds_karp(graph, 0, 3, verbose=True)
    
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"✓ Test passed! Maximum flow = {result}")
    return result == expected


def run_all_tests():
    """Run all test cases"""
    print("\n" + "#"*60)
    print("#" + " "*58 + "#")
    print("#" + "  EDMONDS-KARP ALGORITHM - COMPREHENSIVE TEST SUITE  ".center(58) + "#")
    print("#" + " "*58 + "#")
    print("#"*60)
    
    tests = [
        test_simple_graph,
        test_single_path,
        test_complex_graph,
        test_no_path,
        test_parallel_edges,
        test_bottleneck,
        test_bipartite_matching,
        test_zero_capacity
    ]
    
    results = []
    for test in tests:
        try:
            results.append(test())
        except Exception as e:
            print(f"✗ Test failed with error: {e}")
            results.append(False)
    
    # Summary
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    passed = sum(results)
    total = len(results)
    print(f"Passed: {passed}/{total}")
    print(f"Failed: {total - passed}/{total}")
    
    if passed == total:
        print("\n🎉 All tests passed! The implementation is correct.")
    else:
        print(f"\n⚠ {total - passed} test(s) failed. Please review the implementation.")
    
    print("="*60)


if __name__ == "__main__":
    run_all_tests()
