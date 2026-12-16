class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        pos=0
        for n in nums:
            if n!=val:
                nums[pos]=n
                pos+=1
        val=pos
        return val