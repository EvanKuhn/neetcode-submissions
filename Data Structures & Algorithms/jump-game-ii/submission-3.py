class Solution:
    def jump(self, nums: List[int]) -> int:
        # Edge cases
        if len(nums) == 1:
            return 0


        i = 0  # leftmost index to consider
        r = 0  # rightmost index we can jump to
        jumps = 0
        n = len(nums)

        while i < n:
            print(f"i={i} r={r} jumps={jumps}")

            # Get next range we can jump to
            # i and r will be set to the new range
            r2 = r
            while i <= r:
                r2 = max(r2, i + nums[i])
                i += 1
            r = r2
            jumps += 1

            # See if we succeeded
            if r >= n-1:
                return jumps

        return jumps
