from node import Node


class TwoThreeTree:

    def __init__(self):

        self.root = None
        self.operations = 0

    def add_operation(self):

        self.operations += 1

    def reset_operations(self):

        self.operations = 0

    def search(self, value, node=None):

        self.add_operation()

        if self.root is None:
            return False

        if node is None:
            node = self.root

        if value in node.data:
            return True

        if node.is_leaf():
            return False

        if len(node.data) == 1:

            if value < node.data[0]:
                return self.search(value, node.childs[0])

            return self.search(value, node.childs[1])

        if value < node.data[0]:
            return self.search(value, node.childs[0])

        if value > node.data[1]:
            return self.search(value, node.childs[2])

        return self.search(value, node.childs[1])

    def find_leaf(self, value, node=None):

        self.add_operation()

        if node is None:
            node = self.root

        if node.is_leaf():
            return node

        if len(node.data) == 1:

            if value < node.data[0]:
                return self.find_leaf(value, node.childs[0])

            return self.find_leaf(value, node.childs[1])

        if value < node.data[0]:
            return self.find_leaf(value, node.childs[0])

        if value > node.data[1]:
            return self.find_leaf(value, node.childs[2])

        return self.find_leaf(value, node.childs[1])

    def insert(self, value):

        if self.root is None:
            self.root = Node(value)
            return

        if self.search(value):
            return

        leaf = self.find_leaf(value)

        leaf.data.append(value)
        leaf.data.sort()

        if len(leaf.data) == 3:
            self.split(leaf)

    def split(self, node):

        self.add_operation()

        left_value = node.data[0]
        middle_value = node.data[1]
        right_value = node.data[2]

        left_node = Node(left_value)
        right_node = Node(right_value)

        if node.childs:

            left_node.childs = node.childs[:2]
            right_node.childs = node.childs[2:]

            for child in left_node.childs:
                child.parent = left_node

            for child in right_node.childs:
                child.parent = right_node

        if node.parent is None:

            new_root = Node(middle_value)

            new_root.childs = [left_node, right_node]

            left_node.parent = new_root
            right_node.parent = new_root

            self.root = new_root

            return

        parent = node.parent

        index = parent.childs.index(node)

        parent.childs.pop(index)

        parent.childs.insert(index, right_node)
        parent.childs.insert(index, left_node)

        left_node.parent = parent
        right_node.parent = parent

        parent.data.append(middle_value)
        parent.data.sort()

        if len(parent.data) == 3:
            self.split(parent)

    def delete(self, value):

        self.add_operation()

        node = self.find_node(value)

        if node is None:
            return False

        # Не удаляем последний ключ узла
        if len(node.data) == 1:
            return False

        node.data.remove(value)

        return True

    def find_node(self, value, node=None):

        self.add_operation()

        if self.root is None:
            return None

        if node is None:
            node = self.root

        if value in node.data:
            return node

        if node.is_leaf():
            return None

        if len(node.data) == 1:

            if value < node.data[0]:
                return self.find_node(value, node.childs[0])

            return self.find_node(value, node.childs[1])

        if value < node.data[0]:
            return self.find_node(value, node.childs[0])

        if value > node.data[1]:
            return self.find_node(value, node.childs[2])

        return self.find_node(value, node.childs[1])

    def print_tree(self, node=None, level=0):

        if node is None:
            node = self.root

        print("   " * level + str(node.data))

        for child in node.childs:
            self.print_tree(child, level + 1)