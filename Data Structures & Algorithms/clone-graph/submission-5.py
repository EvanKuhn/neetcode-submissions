"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

from collections import deque

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None

        old_nodes_by_val: dict[int, Node] = {}
        new_nodes_by_val: dict[int, Node] = {}

        # Copy nodes
        to_copy = deque([node])
        while to_copy:
            old_node = to_copy.popleft()
            if old_node.val not in new_nodes_by_val:
                new_node = Node(val=old_node.val)
                old_nodes_by_val[old_node.val] = old_node
                new_nodes_by_val[new_node.val] = new_node
                to_copy.extend(old_node.neighbors)
        
        # Populate neighbors
        for val, new_node in new_nodes_by_val.items():
            old_node = old_nodes_by_val[val]
            for neighbor in old_node.neighbors:
                new_node.neighbors.append(new_nodes_by_val[neighbor.val])

        return new_nodes_by_val[node.val]