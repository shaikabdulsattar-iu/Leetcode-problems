import math

class Solution:
    def maximumProduct(self, nums: list[int]) -> int:
        nums.sort()
        return max(math.prod(nums[-3:]), nums[0] * nums[1] * nums[-1])
        