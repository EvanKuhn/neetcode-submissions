class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # I think the intuition here is that we start with a jump
        # from the first element, which allows us to jump out to 
        # element i at most. We then iterate over each element out
        # to i, and move i rightward as we discover additional jumps.

        # Dump edge case
        if len(nums) == 1:
            return True

        i = 0              # Current index we're searching
        r = 0              # Rightmost index we can jump to
        t = len(nums) - 1  # Target index (i.e. index of last element)

        while i < t:
            # Update r using value at current index
            r = max(r, i + nums[i])
            
            # Check if we can jump to the end
            if r >= t:
                return True

            # Check if we're stuck
            if r <= i:
                return False

            i += 1

        return False
