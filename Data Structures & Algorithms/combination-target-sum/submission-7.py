class Solution:
    # Recursive solution (I peeked)
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        results = []

        def search(i: int, chosen: list, total: int) -> None:
            # If we matched the target, store the chosen numbers
            if total == target:
                results.append(chosen)
                return

            # If we overshot, just return
            if i >= len(nums) or total > target:
                return

            # Recurse: Exclude current card
            search(i+1, chosen, total)

            # Recurse: Include current card
            search(i, chosen + [nums[i]], total + nums[i])

        # Run the recursive search
        search(0, [], 0)
        return results
