# Binary Search Tree (BST) Implementation

This project provides a complete Binary Search Tree (BST) implementation in Python with comprehensive unit tests for all operations.

## Project Overview

A Binary Search Tree is a fundamental data structure that maintains elements in sorted order and provides efficient insertion, search, and deletion operations. This implementation includes:

- **Insert**: Add values to the tree while maintaining BST properties (duplicates are ignored)
- **Search**: Find values in the tree
- **Delete**: Remove values from the tree (handles all three cases: leaf nodes, nodes with one child, and nodes with two children)
- **In-Order Traversal**: Retrieve all values in sorted order

## Project Structure

```
BST/
├── bst.py                    # Python BST implementation
├── test_bst.py               # Python unit tests
└── README.md                 # This file
```

## Features

### Core Operations

1. **Insert**: O(h) average time complexity, where h is the height of the tree
2. **Search**: O(h) average time complexity
3. **Delete**: O(h) average time complexity, correctly handles:
   - Leaf nodes (no children)
   - Nodes with one child
   - Nodes with two children (using in-order successor)
4. **In-Order Traversal**: O(n) time complexity, returns elements in sorted order

### Test Coverage

The implementation includes comprehensive unit tests covering:
- Insertion into empty trees
- Multiple insertions
- Duplicate handling
- Search operations (existing and non-existent values)
- All three deletion cases
- Root node deletion
- Edge cases (empty tree operations, single node operations)
- Complex operation sequences

## Running the Tests

### Prerequisites
- Python 3.6 or higher
- No external dependencies required (uses built-in `unittest` framework)

### Running Tests

From the project directory, run:

```bash
python3 test_bst.py
```

### Expected Output

You should see output similar to:
```
....................
----------------------------------------------------------------------
Ran 20 tests in 0.XXXs

OK
```

## Implementation Details

### Python Implementation

The Python implementation (`bst.py`) consists of two classes:
- `TreeNode`: Represents a single node with value, left child, and right child
- `BinarySearchTree`: Implements the BST with all operations using recursive helper methods

### Design Decisions

1. **Duplicate Handling**: Duplicates are silently ignored during insertion to maintain unique values
2. **Deletion Strategy**: Uses in-order successor (minimum value in right subtree) when deleting nodes with two children
3. **Null Safety**: The implementation handles null/empty tree cases gracefully
4. **Recursion**: All operations use recursion for cleaner, more maintainable code

## Time Complexity

| Operation | Average Case | Worst Case |
|-----------|--------------|------------|
| Insert    | O(log n)     | O(n)       |
| Search    | O(log n)     | O(n)       |
| Delete    | O(log n)     | O(n)       |
| Traversal | O(n)         | O(n)       |

*Note: Worst case occurs when the tree becomes skewed (unbalanced)*

## Space Complexity

- Tree storage: O(n) where n is the number of nodes
- Recursive operations: O(h) stack space where h is the height

