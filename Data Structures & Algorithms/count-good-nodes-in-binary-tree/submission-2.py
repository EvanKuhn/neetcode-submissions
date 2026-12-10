# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        

        def dfs(node: TreeNode | None, max_val_above: int, results: List[int]) -> None:
            if not node:
                return
            # Check current node
            if node.val >= max_val_above:
                results.append(node.val)
            # Search below
            dfs(node.left, max(max_val_above, node.val), results)
            dfs(node.right, max(max_val_above, node.val), results)

        results = []
        dfs(root, root.val, results)
        return len(results)
            