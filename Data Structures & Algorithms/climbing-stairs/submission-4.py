class Solution:
    def climbStairs(self, n: int) -> int:
        memo = {0: 1, 1: 1}
        
        def dfs(i: int) -> int:
            if i not in memo:
                memo[i] = dfs(i-1) + dfs(i-2)
            return memo[i]

        return dfs(n)