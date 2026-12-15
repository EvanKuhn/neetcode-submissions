class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        results = []
        nums = sorted(candidates)
        n = len(nums)

        def search(i: int, chosen: list, total: int) -> None:
            # If we matched the target, store the chosen numbers
            if total == target:
                results.append(chosen)
                return

            # If we overshot, just return
            if i >= n or total > target:
                return

            # Find index of next unique value
            j = i + 1
            while j < n and nums[j] == nums[i]:
                j += 1

            # Recurse: Exclude current card
            if j < n:
                search(j, chosen, total)

            # Recurse: Include current card
            search(i+1, chosen + [nums[i]], total + nums[i])

        # Run the recursive search
        search(0, [], 0)
        return results