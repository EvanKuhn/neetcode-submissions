class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        results = [[]]

        for n in nums:
            more = [l + [n] for l in results]
            results.extend(more)

        return results
