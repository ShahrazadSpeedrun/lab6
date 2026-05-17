# Модель: Обхід бінарного дерева методом BFS (Breadth-First Search)
# Автор: Замковий К. В,, група АІ-233

from flask import Flask, request, jsonify
from collections import deque

app = Flask(__name__)

class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def build_demo_tree():

    root = TreeNode(1)

    root.left = TreeNode(2)
    root.right = TreeNode(3)

    root.left.left = TreeNode(4)
    root.left.right = TreeNode(5)

    root.right.left = TreeNode(6)
    root.right.right = TreeNode(7)

    return root


def bfs(root):

    if not root:
        return []

    queue = deque([root])
    result = []

    while queue:

        node = queue.popleft()

        result.append(node.value)

        if node.left:
            queue.append(node.left)

        if node.right:
            queue.append(node.right)

    return result


@app.route('/calculate', methods=['POST'])
def calculate():

    data = request.get_json()

    start_value = data.get('start', 1)

    root = build_demo_tree()

    traversal = bfs(root)

    return jsonify({
        "algorithm": "Binary Tree Breadth-First Search (BFS)",
        "start_node": start_value,
        "tree_root": root.value,
        "traversal_result": traversal,
        "nodes_visited": len(traversal)
    })

if __name__ == '__main__':
    print("Flask API ready")