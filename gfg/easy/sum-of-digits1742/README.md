# Sum Of Digits

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a positive number **n**. Find the sum of all the digits of n.

 **Examples:** 

```
Input: n = 687
Output: 21
Explanation: Sum of 687's digits: 6 + 8 + 7 = 21
``` ```
Input: n = 12
Output 3
Explanation: Sum of 12's digits: 1 + 2 = 3

```

## Solution

**Language:** Python  
**Runtime:** 0.17 s  
**Memory:** N/A  
**Submitted:** 2026-12-25T10:08:58.830Z  

```py
class Solution:
    def sumOfDigits(self, n):
        # code here
        sum=0
        for i in range(1,n+1,1):
            r=n%10
            n=n//10
            sum=sum+r
        return sum
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/sum-of-digits1742/1)