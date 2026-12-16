class Solution:
    def numberOfSteps(self, num: int) -> int:
        a=0
        while(num>0):
            if num%2==0:
                num=num/2
                print(f"{num} is even; divide by 2 and obtain {a}")
            else:
                num-=1
                print(f"{num} is odd; subtract by 1 and obtain {a}")
            a+=1
        return a
         