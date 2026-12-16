class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        pos=0
        for n in nums:
            if n!=0:
                nums[pos]=n
                pos+=1
        while pos<len(nums):
            nums[pos]=0
            pos+=1