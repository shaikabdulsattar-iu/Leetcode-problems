class Solution:
    def subarrayGCD(self, nums: List[int], k: int) -> int:
        count = 0
        
        import math

        for i in range(len(nums)):
            GCD = nums[i]
            for j in range(i,len(nums)):
                GCD = math.gcd(GCD,nums[j])
                if GCD == k:
                    count += 1

        return count