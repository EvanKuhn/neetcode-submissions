class Solution:
    # Bottom-up dynamic programming
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 0:
            return 0
        if n == 1:
            return nums[0]

        totals = [0] * n
        totals[0] = nums[0]
        totals[1] = max(nums[0], nums[1])

        for i in range(2, n):
            totals[i] = max(
                nums[i] + totals[i-2],  # Rob current house
                totals[i-1]             # Skip current house
            )
        return totals[n-1]
            
        