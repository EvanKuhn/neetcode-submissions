class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums)-1

        while r-l > 1:
            m = l + ((r-l) // 2)
            #print(f"l={l} m={m} r={r}")

            if target < nums[m]:
                r = m
            elif target > nums[m]:
                l = m
            else:
                return m

        if nums[l] == target:
            return l
        if nums[r] == target:
            return r
        return -1