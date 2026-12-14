class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        min_cost_at_step = [0] * (n+1)
        
        for i in range(2, n+1):
            min_cost_at_step[i] = min(
                min_cost_at_step[i-1] + cost[i-1],
                min_cost_at_step[i-2] + cost[i-2]
            )

        print(min_cost_at_step)
        
        return min_cost_at_step[n]
        

        