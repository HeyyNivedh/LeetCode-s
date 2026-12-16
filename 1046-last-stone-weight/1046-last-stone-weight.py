class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        while len(stones)>=2:
            stones.sort()
            x = stones[-1]
            y = stones[-2]   
            if (x!= y):
                stones.pop()
                stones.pop()
                stones.append(x-y)
            else:
                stones.pop()
                stones.pop()
        return stones[0] if stones else 0