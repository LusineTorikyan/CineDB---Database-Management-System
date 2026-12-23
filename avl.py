class AVLNode:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.left = None
        self.right = None
        self.height = 1

class AVLTree:
    def __init__(self):
        self.root = None

    def height(self, node):
        if node is None:
            return 0
        return node.height

    def balance_factor(self, node):
        if node is None:
            return 0
        return self.height(node.left) - self.height(node.right)

    def update_height(self, node):
        node.height = 1 + max(self.height(node.left), self.height(node.right))

    def rotate_left(self, node):
        y = node.right
        T2 = y.left

        y.left = node
        node.right = T2
        self.update_height(node)
        self.update_height(y)

        return y

    def rotate_right(self, node):
        x = node.left
        T2 = x.right
        x.right = node
        node.left = T2

        self.update_height(node)
        self.update_height(x)

        return x

    def rebalance(self, node):
        self.update_height(node)
        balance = self.balance_factor(node)

        if balance > 1:
            if self.balance_factor(node.left) < 0:
                node.left = self.rotate_left(node.left)

            return self.rotate_right(node)

        if balance < -1:
            if self.balance_factor(node.right)>0:
                node.right = self.rotate_right(node.right)

            return self.rotate_left(node)

        return node

    def insert(self, key, value): #O(logn)
        self.root = self._insert(self.root, key, value)

    def _insert(self, node, key, value):
        if node is None:
            return AVLNode(key, value)

        if key < node.key:
            node.left = self._insert(node.left, key, value)
        elif key>node.key:
            node.right = self._insert(node.right, key, value)
        else:
            node.value = value
            return node
        return self.rebalance(node)

    def search(self, key): #O(logn)
        node = self.root
        while node is not None:
            if key == node.key:
                return node.value
            elif key<node.key:
                node = node.left
            else:
                node = node.right
        return None

    def max_node(self, node):
        while node.right is not None:
            node = node.right

        return node

    def min_node(self, node):
        while node.left is not None:
            node = node.left
        return node

    
    def delete(self, key): #O(logn)
        self.root = self._delete(self.root, key)

    def _delete(self, node, key):
        if node is None:
            return None
        if key<node.key:
            node.left = self._delete(node.left, key)
        elif key > node.key:
            node.right = self._delete(node.right, key)
        else:
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left
            predecessor = self.max_node(node.left)
            node.key = predecessor.key
            node.value = predecessor.value
            node.left = self._delete(node.left, predecessor.key)

        return self.rebalance(node)

    def range_query(self, low, high):
        results = []
        self._range_query(self.root, low, high, results)
        return results

    def _range_query(self, node, low, high, results):
        if node is None:
            return
        if low<node.key:
            self._range_query(node.left, low, high, results)
        if low<= node.key <= high:
            results.append((node.key, node.value))
        if high > node.key:
            self._range_query(node.right, low, high, results)


    

