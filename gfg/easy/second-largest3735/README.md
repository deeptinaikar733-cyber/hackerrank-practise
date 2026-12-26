# Second Largest

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an array of positive integers **arr[]**, return the second largest element from the array. If the second largest element doesn't exist then return -1 **.** 

 **Note:** The second largest element should not be equal to the largest element.

 **Examples:** 

```
Input: arr[] = [12, 35, 1, 10, 34, 1]
Output: 34
Explanation: The largest element of the array is 35 and the second largest element is 34.
``` ```
Input: arr[] = [10, 5, 10]
Output: 5
Explanation: The largest element of the array is 10 and the second largest element is 5.
``` ```
Input: arr[] = [10, 10, 10]
Output: -1
Explanation: The largest element of the array is 10 and the second largest element does not exist.
```

## Solution

**Language:** Python  
**Runtime:** 0.21 s  
**Memory:** N/A  
**Submitted:** 2026-12-26T14:27:29.974Z  

```py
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
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/second-largest3735/1)