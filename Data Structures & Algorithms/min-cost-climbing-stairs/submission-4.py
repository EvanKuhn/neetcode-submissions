class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        memo = {}
        
        def dfs(i: int) -> int:
            if i >= n:
                return 0
            if i not in memo:
                result = cost[i] + min(dfs(i+1), dfs(i+2))
                memo[i] = result
            return memo[i]
        
        return min(dfs(0), dfs(1))
