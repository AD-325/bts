class TreeNode:
    """
    A node in the binary search tree.
    """
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:
    """
    A Binary Search Tree implementation with insert, search, delete,
    and in-order traversal operations.
    """
    def __init__(self):
        self.root = None

    def insert(self, value):
        """
        Insert a value into the BST. Duplicates are ignored.

        Args:
            value: The value to insert
        """
        if self.root is None:
            self.root = TreeNode(value)
        else:
            self._insert_recursive(self.root, value)

    def _insert_recursive(self, node, value):
        """
        Recursive helper method for insertion.

        Args:
            node: Current node in the traversal
            value: The value to insert
        """
        if value < node.value:
            if node.left is None:
                node.left = TreeNode(value)
            else:
                self._insert_recursive(node.left, value)
        elif value > node.value:
            if node.right is None:
                node.right = TreeNode(value)
            else:
                self._insert_recursive(node.right, value)
        # If value == node.value, it's a duplicate; ignore it

    def search(self, value):
        """
        Search for a value in the BST.

        Args:
            value: The value to search for

        Returns:
            TreeNode if found, None otherwise
        """
        return self._search_recursive(self.root, value)

    def _search_recursive(self, node, value):
        """
        Recursive helper method for searching.

        Args:
            node: Current node in the traversal
            value: The value to search for

        Returns:
            TreeNode if found, None otherwise
        """
        if node is None:
            return None

        if value == node.value:
            return node
        elif value < node.value:
            return self._search_recursive(node.left, value)
        else:
            return self._search_recursive(node.right, value)

    def delete(self, value):
        """
        Delete a value from the BST.

        Args:
            value: The value to delete
        """
        self.root = self._delete_recursive(self.root, value)

    def _delete_recursive(self, node, value):
        """
        Recursive helper method for deletion.

        Args:
            node: Current node in the traversal
            value: The value to delete

        Returns:
            The modified subtree
        """
        if node is None:
            return None

        if value < node.value:
            node.left = self._delete_recursive(node.left, value)
        elif value > node.value:
            node.right = self._delete_recursive(node.right, value)
        else:
            # Node with the value found
            # Case 1: No children (leaf node)
            if node.left is None and node.right is None:
                return None

            # Case 2: One child
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left

            # Case 3: Two children
            # Find the in-order successor (smallest value in right subtree)
            successor = self._find_min(node.right)
            node.value = successor.value
            node.right = self._delete_recursive(node.right, successor.value)

        return node

    def _find_min(self, node):
        """
        Find the node with the minimum value in a subtree.

        Args:
            node: Root of the subtree

        Returns:
            Node with minimum value
        """
        current = node
        while current.left is not None:
            current = current.left
        return current

    def inorder_traversal(self):
        """
        Perform in-order traversal of the BST.

        Returns:
            List of values in sorted order
        """
        result = []
        self._inorder_recursive(self.root, result)
        return result

    def _inorder_recursive(self, node, result):
        """
        Recursive helper method for in-order traversal.

        Args:
            node: Current node in the traversal
            result: List to accumulate values
        """
        if node is not None:
            self._inorder_recursive(node.left, result)
            result.append(node.value)
            self._inorder_recursive(node.right, result)


def main():
    """
    Demonstration of BST functionality.
    """
    print("=" * 60)
    print("Binary Search Tree (BST) Demonstration")
    print("=" * 60)

    # Create a new BST
    bst = BinarySearchTree()
    print("\n1. Creating an empty BST...")
    print(f"   Tree contents: {bst.inorder_traversal()}")

    # Insert values
    print("\n2. Inserting values: 50, 30, 70, 20, 40, 60, 80")
    values_to_insert = [50, 30, 70, 20, 40, 60, 80]
    for value in values_to_insert:
        bst.insert(value)
    print(f"   Tree contents (in-order): {bst.inorder_traversal()}")

    # Try inserting a duplicate
    print("\n3. Attempting to insert duplicate value: 40")
    bst.insert(40)
    print(f"   Tree contents (duplicates ignored): {bst.inorder_traversal()}")

    # Search for values
    print("\n4. Searching for values:")
    search_values = [40, 25, 80]
    for value in search_values:
        result = bst.search(value)
        if result:
            print(f"   ✓ Found {value} in the tree")
        else:
            print(f"   ✗ {value} not found in the tree")

    # Insert more values
    print("\n5. Inserting additional values: 10, 25, 35, 65")
    additional_values = [10, 25, 35, 65]
    for value in additional_values:
        bst.insert(value)
    print(f"   Tree contents (in-order): {bst.inorder_traversal()}")

    # Delete a leaf node
    print("\n6. Deleting leaf node: 10")
    bst.delete(10)
    print(f"   Tree contents: {bst.inorder_traversal()}")

    # Delete a node with one child
    print("\n7. Deleting node with one child: 20")
    bst.delete(20)
    print(f"   Tree contents: {bst.inorder_traversal()}")

    # Delete a node with two children
    print("\n8. Deleting node with two children: 30")
    bst.delete(30)
    print(f"   Tree contents: {bst.inorder_traversal()}")

    # Delete the root
    print("\n9. Deleting root node: 50")
    bst.delete(50)
    print(f"   Tree contents: {bst.inorder_traversal()}")

    # Final state
    print("\n10. Final tree state:")
    print(f"    Tree contents (in-order): {bst.inorder_traversal()}")
    print(f"    Number of nodes: {len(bst.inorder_traversal())}")

    print("\n" + "=" * 60)
    print("Demonstration complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()
