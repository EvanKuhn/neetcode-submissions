class Solution:
    def solve(self, nums: List[int]) -> int:
        n = len(nums)
        # if n == 0:
        #     return 0
        # if n == 1:
        #     return nums[0]

        totals = [0] * n
        totals[0] = nums[0]
        totals[1] = max(nums[0:2])

        for i in range(2, n):
            totals[i] = max(totals[i-1], nums[i] + totals[i-2])
        return totals[n-1]


    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 0:
            return 0
        if n == 1:
            return nums[0]
        if n == 2:
            return max(nums[0:2])
        return max(
            self.solve(nums[1:]),  # Skip first house, allow last
            self.solve(nums[:-1])  # Rob first house, prevent last
        )
        