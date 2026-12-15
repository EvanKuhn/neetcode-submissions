class Solution:
    # Iterative solution that I just reimplement every time
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        results = []
        n = len(nums)

        # For every number
        for i in range(n):
            # Get the current number, and the "rest" (including this number)
            num = nums[i]
            rest = nums[i:]
            
            # If we matched the target, save this number as a result!
            if num == target:
                results.append([num])
            # Else if there is more searching to do, recurse
            elif num < target:
                # Find results for the 'rest' of the numbers, and add the
                # current number to those results lists. If no results were
                # found, do not save anything.
                rest_results = self.combinationSum(rest, target-num)
                results.extend([[num] + r for r in rest_results])

        return results
