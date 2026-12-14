class Solution:
    def climbStairs(self, n: int) -> int:
        memo = {0: 1, 1: 1}
        def dfs(n: int) -> int:
            if n in memo:
                return memo[n]
            result = dfs(n-1) + dfs(n-2)
            memo[n] = result
            return result
        return dfs(n)
