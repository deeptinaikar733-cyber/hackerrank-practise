class Solution:
    def sumOfDigits(self, n):
        # code here
        sum=0
        for i in range(1,n+1,1):
            r=n%10
            n=n//10
            sum=sum+r
        return sum