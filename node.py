class Node:

    def __init__(self, data=None, parent=None):

        self.data = []
        self.childs = []
        self.parent = parent

        if data is not None:
            self.data.append(data)

    def is_leaf(self):

        return len(self.childs) == 0