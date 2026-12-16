class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        uniq=list(set(nums))
        uniq.sort()
        print(uniq)
        nums[:]=uniq
        print(nums)