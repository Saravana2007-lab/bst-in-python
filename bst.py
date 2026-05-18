class Node:

    def __init__(self, data):

        self.data = data

        self.left = None

        self.right = None


def insert(root, value):

    if root is None:
        return Node(value)

    if value < root.data:

        root.left = insert(root.left, value)

    else:

        root.right = insert(root.right, value)

    return root



root = Node(50)

insert(root, 30)

insert(root, 70)

insert(root, 20)

insert(root, 40)

print(root.data)

print(root.left.data)

print(root.right.data)