class Solution:
    def getSecondLargest(self, arr: list[int]) -> int:
        # code here
        largest=float('-inf')
        second=float('-inf')
        for i in arr:
            if i>largest:
                second=largest
                largest=i
            elif i<largest and i>second:
                second=i
        if second==float('-inf'):
            return -1
        return second