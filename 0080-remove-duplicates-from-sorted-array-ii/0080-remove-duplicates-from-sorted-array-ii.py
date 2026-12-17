class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        i=0
        j=0
        count=0
        for j in range(len(nums)):
            if j==0 or nums[j]!=nums[j-1]:
                count=1
            else:
                count+=1
            
            if count<=2:
                nums[i]=nums[j]
                i+=1
        return i
             
