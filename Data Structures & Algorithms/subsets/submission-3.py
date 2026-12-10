class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        
        # Base case: empty list
        if n == 0:
            return [[]]

        # Pick first value, get subset of remaining
        value = nums[0]
        rest = nums[1:]

        rest_subsets = self.subsets(rest)
        rest_subsets_w_value = [[value] + ss for ss in rest_subsets]
        
        # Results equal subsets WITHOUT value plus subsets WITH value
        return rest_subsets + rest_subsets_w_value
        # results = []
        # results.extend(rest_subsets)
        # results.extend(rest_subsets_w_value)

        # return results
