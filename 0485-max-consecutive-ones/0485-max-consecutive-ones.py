class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        Max=0
        count1=0
        for n in nums:
            if n==1:
                count1+=1
                Max=max(count1,Max)
            else:
                count1=0
        return Max    