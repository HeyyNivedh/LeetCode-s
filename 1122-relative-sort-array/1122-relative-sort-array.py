class Solution:
    def relativeSortArray(self, arr1: list[int], arr2: list[int]) -> list[int]:
        freq={}
        for num in arr1:
            if num in freq:
                freq[num]+=1
            else:
                freq[num]=1
        result=[]
        for num in arr2:
            for i in range(freq[num]):
                result.append(num)
            del freq[num]
        for num in sorted(freq):
            for i in range(freq[num]):
                result.append(num)
        return result