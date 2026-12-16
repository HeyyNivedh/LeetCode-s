class Solution:
    def largestNumber(self, nums: list[int]) -> str:
        arr = list(map(str, nums))
        arr.sort(key=cmp_to_key(lambda a, b: -1 if a+b > b+a else 1))
        return ''.join(arr) if arr[0] != '0' else '0'