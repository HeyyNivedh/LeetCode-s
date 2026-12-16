class Solution:
    def maximumUnits(self, boxTypes: list[list[int]], truckSize: int) -> int:
        boxTypes.sort(key=lambda x: x[1], reverse=True)
        total=0

        for boxes,units in boxTypes:
            if boxes <= truckSize:
                total += boxes*units
                truckSize -= boxes
            else:
                total += truckSize*units
                truckSize=0
        return total
        
