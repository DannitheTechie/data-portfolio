"""Binary search tree with in-order, pre-order and post-order traversal."""


class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


def insert(root, key):
    if root is None:
        return Node(key)
    if key < root.key:
        root.left = insert(root.left, key)
    else:
        root.right = insert(root.right, key)
    return root


def inorder(root):
    return inorder(root.left) + [root.key] + inorder(root.right) if root else []


def preorder(root):
    return [root.key] + preorder(root.left) + preorder(root.right) if root else []


def postorder(root):
    return postorder(root.left) + postorder(root.right) + [root.key] if root else []


if __name__ == "__main__":
    tree = None
    for character in "MGATREEPYQ":
        tree = insert(tree, character)
    print("In-order:  ", " ".join(inorder(tree)))
    print("Pre-order: ", " ".join(preorder(tree)))
    print("Post-order:", " ".join(postorder(tree)))
