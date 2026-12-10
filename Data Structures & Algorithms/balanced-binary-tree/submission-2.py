# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

Result = namedtuple('Result', ['height', 'status'])

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True

        def dfs(root: Optional[TreeNode]) -> Result:
            if not root:
                return Result(0, True)
            rl = dfs(root.left)
            rr = dfs(root.right)
            max_height = 1 + max(rl.height, rr.height)
            cur_status = rl.status and rr.status and (-1 <= (rl.height - rr.height) <= 1)
            return Result(max_height, cur_status)

        return dfs(root).status
