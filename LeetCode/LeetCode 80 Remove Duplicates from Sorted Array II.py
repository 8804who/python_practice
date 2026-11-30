class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        s = 0
        for i in range(len(nums)-1, 0, -1):
            if nums[i] == nums[i-1]:
                if s == 0:
                    s = 1
                else:
                    nums.pop(i)
            else:
                s = 0