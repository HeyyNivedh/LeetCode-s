class Solution:
    def pivotArray(self, nums: list[int], pivot: int) -> list[int]:
        small=[]
        big=[]
        p=[]
        left=0
        right=len(nums)-1
        for val in nums:
            if val<pivot:
                small.append(val)
            elif val>pivot:
                big.append(val)
            else:
                p.append(val)
        return small+p+big
            


             