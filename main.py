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


if __name__ == "__main__":
    main()
