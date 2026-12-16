class Solution:
    def passThePillow(self, n: int, time: int) -> int:
        pos=1
        dir=1
        while(time):
            if pos==1:
                dir=1
            if pos==n:
                dir=-1
            pos+=dir
            time-=1
        return pos