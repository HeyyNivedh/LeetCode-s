class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        left = max(weights)
        right = sum(weights)

        while left<right:
            mid=(left+right)//2
            days_needed=1
            current_load=0
            for weight in weights:
                if current_load+weight<=mid:
                    current_load+=weight
                else:
                    days_needed+=1
                    current_load=weight
            if days_needed<=days:
                right=mid
            else:
                left=mid+1
        return left
            