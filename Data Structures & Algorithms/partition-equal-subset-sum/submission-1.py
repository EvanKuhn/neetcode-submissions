class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        # Get total sum. We want to target half.
        total = sum(nums)
        if total % 2 == 1:
            return False

        # Remember failed (i, cursum) states
        failed = set()

        def search(target: int, i: int = 0, cursum: int = 0) -> bool:
            # Memoization
            key = (i, cursum)
            if key in failed:
                return False
                
            # Does adding the current number let us reach the target?
            if cursum + nums[i] == target:
                return True

            # If we're at the end, return False
            if i == len(nums)-1:
                return False

            # Recurse with the current number
            if search(target, i + 1, cursum + nums[i]):
                return True

            # Recurse without the current number
            if search(target, i + 1, cursum):
                return True

            failed.add(key)
            return False

        return search(total / 2)
