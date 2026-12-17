class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        arr=[]
        for num in nums:
            arr.append(num*num)
        arr.sort()
        return arr