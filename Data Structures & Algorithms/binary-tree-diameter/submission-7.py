# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

Result = namedtuple('Result', ['maxlen', 'maxdiam'])

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0

        def dfs(root: Optional[TreeNode]) -> Result:
            if not root:
                return Result(0,0)
            lr = dfs(root.left)
            rr = dfs(root.right)
            maxlen = max(lr.maxlen, rr.maxlen)
            curdiam = lr.maxlen + rr.maxlen
            maxdiam = max(lr.maxdiam, rr.maxdiam, curdiam)
            return Result(maxlen=maxlen+1, maxdiam=maxdiam)

        res: Result = dfs(root)
        return res.maxdiam