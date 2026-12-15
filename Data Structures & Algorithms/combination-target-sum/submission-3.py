class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        results = []
        n = len(nums)

        for i in range(n):
            num = nums[i]
            rest = nums[i:]
            
            if num == target:
                results.append([num])
            elif num < target:
                rest_results = self.combinationSum(rest, target-num)
                results.extend([[num] + r for r in rest_results])

        return results
