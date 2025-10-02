from collections import deque

from tree.base import BaseTree, Node


class BinaryTree(BaseTree):
    """A binary tree implementation that supports insertion using breadth-first search (BFS).

    This class extends BaseTree and provides methods for inserting nodes level by level,
    finding specific nodes, and performing various tree traversals (BFS, pre-order, in-order, post-order).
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
    
    def bfs(self):
        """Perform breadth-first search traversal of the binary tree.

        Returns a list of node keys in level-order (left to right, top to bottom).

        :return: List of keys in BFS order.
        :rtype: list
        """
        q = deque([])
        
        if not self.root:
            return []

        q.append(self.root)
        res = []
        
        while q:
            node = q.popleft()
            res.append(node.key)
            
            if node.left:
                q.append(node.left)
            
            if node.right:
                q.append(node.right)
        
        return res
    
    def pre_order(self):
        """Perform pre-order traversal of the binary tree.

        Returns a list of node keys in pre-order (root, left subtree, right subtree).

        :return: List of keys in pre-order.
        :rtype: list
        """
        res = []
        
        def _pre_order(root):
            nonlocal res
            
            if not root:
                return
            
            res.append(root.key)
            _pre_order(root.left)
            _pre_order(root.right)
        
        _pre_order(self.root)
        return res

    def in_order(self):
        """Perform in-order traversal of the binary tree.

        Returns a list of node keys in in-order (left subtree, root, right subtree).

        :return: List of keys in in-order.
        :rtype: list
        """
        res = []
        
        def _in_order(root):
            nonlocal res
            
            if not root:
                return
            
            _in_order(root.left)
            res.append(root.key)
            _in_order(root.right)
        
        _in_order(self.root)
        return res
        
    def post_order(self):
        """Perform post-order traversal of the binary tree.

        Returns a list of node keys in post-order (left subtree, right subtree, root).

        :return: List of keys in post-order.
        :rtype: list
        """
        res = []
        
        def _post_order(root):
            nonlocal res
            
            if not root:
                return
            
            _post_order(root.left)
            _post_order(root.right)
            res.append(root.key)
        
        _post_order(self.root)
        return res
        