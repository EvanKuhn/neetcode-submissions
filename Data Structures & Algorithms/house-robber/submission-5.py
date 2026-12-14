class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        memo = {}
        
        def findmax(i: int) -> int:
            if i >= n:
                return 0
            if i not in memo:
                memo[i] = max(
                    nums[i] + findmax(i+2),  # Rob current house
                    findmax(i+1)             # Skip current house
                )
            return memo[i]

        return findmax(0)
