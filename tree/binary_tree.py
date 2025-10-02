from collections import deque

from tree.base import BaseTree, Node


class BinaryTree(BaseTree):
    """A binary tree implementation that supports insertion using breadth-first search (BFS).

    This class extends BaseTree and provides methods for inserting nodes level by level
    and finding specific nodes in the tree.
    """

    def insert_bfs(self, key):
        """Insert a new node with the given key into the binary tree using BFS traversal.

        The insertion follows level-order: new nodes are added to the leftmost available
        position at the deepest level. If the tree is empty, the new node becomes the root.

        :param key: The key value for the new node.
        :type key: str | int | float
        """
        if not self.root:
            self.root = Node(key)
            return

        last = self.find_last_non_leaf_node()
        node = Node(key)
       
        if last.left and not last.right:
            last.right = node
        elif last.right and not last.left:
            last.left = node
        else:
            self.find_last_node().left = node

    def find_last_node(self):
        """Find the last node in the binary tree using level-order traversal.

        The last node is the rightmost node at the deepest level of the tree.

        :return: The last node in the tree, or None if the tree is empty.
        :rtype: Node | None
        """
        if not self.root:
            return self.root
        
        q = deque([])
        q.append(self.root)
        last = None
        
        while q:
            node = q.popleft()
            last = node
            
            if node.left:
                q.append(node.left)
            
            if node.right:
                q.append(node.right)
            
        return last
    
    def find_last_non_leaf_node(self):
        """Find the last non-leaf node in the binary tree using level-order traversal.

        A non-leaf node is one that has at least one child. This method returns the
        last such node encountered during BFS traversal.

        :return: The last non-leaf node, or the root if no non-leaf nodes exist.
        :rtype: Node | None
        """
        if not self.root:
            return self.root
        
        q = deque([])
        q.append(self.root)
        last = None
        
        while q:
            node = q.popleft()
            
            if node.left:
                q.append(node.left)
            
            if node.right:
                q.append(node.right)
            
            if node.left or node.right:
                last = node
            
        return last or self.root