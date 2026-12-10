class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        results = []

        for i in range(len(nums)):
            value = nums[i]
            rest = nums[i:]

            if value == target:
                results.append([value])
            elif value < target:
                subresults = self.combinationSum(rest, target-value)
                results.extend([value] + r for r in subresults)

        return results
