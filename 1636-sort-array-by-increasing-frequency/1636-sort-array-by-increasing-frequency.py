class Solution:
    def frequencySort(self, nums: list[int]) -> list[int]:
        freq={}
        for val in nums:
            freq[val] = freq.get(val,0)+1
        return sorted(nums, key=lambda x: (freq[x],-x))