from collections import Counter
class Solution:
    def repeatedNTimes(self, nums: list[int]) -> int:
        count = Counter(nums)
        for i,j in count.items():
            if  j >= 2:
                return i

        