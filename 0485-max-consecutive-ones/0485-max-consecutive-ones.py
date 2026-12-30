class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        curr = 0
        best = 0
        for num in nums:
            if num == 1:
                curr += 1
                if curr > best:
                    best = curr
            else:
                curr = 0
        return best