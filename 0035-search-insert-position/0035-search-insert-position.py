class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        for i in range(len(nums)):
            if nums[i] == target:
                return i
        nums.append(target)
        nums.sort()
        return nums.index(target)        

        