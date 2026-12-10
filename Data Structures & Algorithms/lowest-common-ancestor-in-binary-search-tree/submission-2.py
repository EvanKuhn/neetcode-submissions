# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

Result = namedtuple('Result', ['found', 'lca'])


class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:

        def dfs(node: Optional[TreeNode], p: TreeNode, q: TreeNode) -> Result:
            if not node:
                return Result([], None)

            rl = dfs(node.left, p, q)
            rr = dfs(node.right, p, q)

            if rl.lca:
                return rl
            if rr.lca:
                return rr

            # if we found nodes in both left and right, this is the lca
            if rl.found and rr.found:
                return Result(found=rl.found+rr.found, lca=node)


            # What have we found so far?
            found = rl.found + rr.found
            if node == p:
                found.append(p)
            if node == q:
                found.append(q)
            lca = node if len(found) == 2 else None
            return Result(found, lca)

        return dfs(root, p, q).lca


        