import unittest
from bst import BinarySearchTree, TreeNode


class TestBinarySearchTree(unittest.TestCase):
    """
    Comprehensive unit tests for the BinarySearchTree implementation.
    """

    def setUp(self):
        """
        Set up a fresh BST instance before each test.
        """
        self.bst = BinarySearchTree()

    def test_insert_into_empty_tree(self):
        """
        Test inserting a value into an empty tree.
        """
        self.bst.insert(10)
        self.assertIsNotNone(self.bst.root)
        self.assertEqual(self.bst.root.value, 10)
        self.assertIsNone(self.bst.root.left)
        self.assertIsNone(self.bst.root.right)

    def test_insert_multiple_values(self):
        """
        Test inserting multiple values and verify tree structure.
        """
        self.bst.insert(50)
        self.bst.insert(30)
        self.bst.insert(70)
        self.bst.insert(20)
        self.bst.insert(40)
        self.bst.insert(60)
        self.bst.insert(80)

        self.assertEqual(self.bst.root.value, 50)
        self.assertEqual(self.bst.root.left.value, 30)
        self.assertEqual(self.bst.root.right.value, 70)
        self.assertEqual(self.bst.root.left.left.value, 20)
        self.assertEqual(self.bst.root.left.right.value, 40)

    def test_insert_duplicates(self):
        """
        Test that duplicate values are ignored.
        """
        self.bst.insert(50)
        self.bst.insert(30)
        self.bst.insert(70)
        self.bst.insert(30)  # Duplicate
        self.bst.insert(50)  # Duplicate

        # In-order traversal should not contain duplicates
        result = self.bst.inorder_traversal()
        self.assertEqual(result, [30, 50, 70])
        self.assertEqual(len(result), 3)

    def test_search_existing_value(self):
        """
        Test searching for values that exist in the tree.
        """
        self.bst.insert(50)
        self.bst.insert(30)
        self.bst.insert(70)
        self.bst.insert(20)

        node = self.bst.search(30)
        self.assertIsNotNone(node)
        self.assertEqual(node.value, 30)

        root_node = self.bst.search(50)
        self.assertIsNotNone(root_node)
        self.assertEqual(root_node.value, 50)

    def test_search_non_existent_value(self):
        """
        Test searching for values that don't exist in the tree.
        """
        self.bst.insert(50)
        self.bst.insert(30)
        self.bst.insert(70)

        node = self.bst.search(100)
        self.assertIsNone(node)

        node = self.bst.search(25)
        self.assertIsNone(node)

    def test_search_empty_tree(self):
        """
        Test searching in an empty tree.
        """
        node = self.bst.search(50)
        self.assertIsNone(node)

    def test_delete_leaf_node(self):
        """
        Test deleting a leaf node (no children).
        """
        self.bst.insert(50)
        self.bst.insert(30)
        self.bst.insert(70)
        self.bst.insert(20)
        self.bst.insert(40)

        self.bst.delete(20)  # Delete leaf node
        self.assertIsNone(self.bst.search(20))
        result = self.bst.inorder_traversal()
        self.assertEqual(result, [30, 40, 50, 70])

    def test_delete_node_with_one_child(self):
        """
        Test deleting a node with one child.
        """
        self.bst.insert(50)
        self.bst.insert(30)
        self.bst.insert(70)
        self.bst.insert(60)

        self.bst.delete(70)  # Node with only left child
        self.assertIsNone(self.bst.search(70))
        result = self.bst.inorder_traversal()
        self.assertEqual(result, [30, 50, 60])

        # Test node with only right child
        self.bst = BinarySearchTree()
        self.bst.insert(50)
        self.bst.insert(30)
        self.bst.insert(70)
        self.bst.insert(80)

        self.bst.delete(70)
        self.assertIsNone(self.bst.search(70))
        result = self.bst.inorder_traversal()
        self.assertEqual(result, [30, 50, 80])

    def test_delete_node_with_two_children(self):
        """
        Test deleting a node with two children.
        """
        self.bst.insert(50)
        self.bst.insert(30)
        self.bst.insert(70)
        self.bst.insert(20)
        self.bst.insert(40)
        self.bst.insert(60)
        self.bst.insert(80)

        self.bst.delete(30)  # Node with two children
        self.assertIsNone(self.bst.search(30))
        result = self.bst.inorder_traversal()
        self.assertEqual(result, [20, 40, 50, 60, 70, 80])

    def test_delete_root_node(self):
        """
        Test deleting the root node.
        """
        self.bst.insert(50)
        self.bst.insert(30)
        self.bst.insert(70)
        self.bst.insert(20)
        self.bst.insert(40)
        self.bst.insert(60)
        self.bst.insert(80)

        self.bst.delete(50)  # Delete root
        self.assertIsNone(self.bst.search(50))
        result = self.bst.inorder_traversal()
        self.assertEqual(result, [20, 30, 40, 60, 70, 80])

    def test_delete_non_existent_value(self):
        """
        Test deleting a value that doesn't exist (should not raise error).
        """
        self.bst.insert(50)
        self.bst.insert(30)
        self.bst.insert(70)

        self.bst.delete(100)  # Should not raise error
        result = self.bst.inorder_traversal()
        self.assertEqual(result, [30, 50, 70])

    def test_delete_from_empty_tree(self):
        """
        Test deleting from an empty tree (should not raise error).
        """
        self.bst.delete(50)  # Should not raise error
        result = self.bst.inorder_traversal()
        self.assertEqual(result, [])

    def test_inorder_traversal_empty_tree(self):
        """
        Test in-order traversal of an empty tree.
        """
        result = self.bst.inorder_traversal()
        self.assertEqual(result, [])

    def test_inorder_traversal_returns_sorted_list(self):
        """
        Test that in-order traversal returns a sorted list.
        """
        values = [50, 30, 70, 20, 40, 60, 80, 10, 25, 35, 65]
        for value in values:
            self.bst.insert(value)

        result = self.bst.inorder_traversal()
        expected = sorted(values)
        self.assertEqual(result, expected)

    def test_inorder_traversal_single_node(self):
        """
        Test in-order traversal with a single node.
        """
        self.bst.insert(42)
        result = self.bst.inorder_traversal()
        self.assertEqual(result, [42])

    def test_complex_operations_sequence(self):
        """
        Test a complex sequence of insert, search, and delete operations.
        """
        # Build a tree
        values = [50, 30, 70, 20, 40, 60, 80]
        for value in values:
            self.bst.insert(value)

        # Verify structure
        self.assertEqual(self.bst.inorder_traversal(), [20, 30, 40, 50, 60, 70, 80])

        # Delete some nodes
        self.bst.delete(20)
        self.bst.delete(70)
        self.assertEqual(self.bst.inorder_traversal(), [30, 40, 50, 60, 80])

        # Add new nodes
        self.bst.insert(25)
        self.bst.insert(75)
        self.assertEqual(self.bst.inorder_traversal(), [25, 30, 40, 50, 60, 75, 80])

        # Search for values
        self.assertIsNotNone(self.bst.search(25))
        self.assertIsNotNone(self.bst.search(75))
        self.assertIsNone(self.bst.search(20))
        self.assertIsNone(self.bst.search(70))


if __name__ == '__main__':
    unittest.main()
