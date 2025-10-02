from tree.binary_tree import BinaryTree


def main():
    tree = BinaryTree()

    tree.insert_bfs(1)
    tree.insert_bfs(2)
    tree.insert_bfs(3)
    tree.insert_bfs(4)
    tree.insert_bfs(5)
    tree.insert_bfs(6)
    tree.insert_bfs(7)
    
    print(tree)
    print("BFS:", tree.bfs())
    print("Pre-Order:", tree.pre_order())
    print("In-Order:", tree.in_order())
    print("Post-Order:", tree.post_order())


if __name__ == "__main__":
    main()
