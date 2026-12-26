# Move All Zeroes to End

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an array **arr[]** of non-negative integers, move all the zeros to the end of the array while maintaining the relative order of the non-zero elements. Perform the operation in place, without using an extra array.

 **Examples:** 

```
Input: arr[] = [1, 2, 0, 4, 3, 0, 5, 0]
Output: [1, 2, 4, 3, 5, 0, 0, 0]
Explanation: The three zeros are moved to the end while the order of the non-zero elements remains unchanged.

``` ```
Input: arr[] = [10, 20, 30]
Output: [10, 20, 30]
Explanation: No change in array as there are no 0s.

``` ```
Input: arr[] = [0, 0]
Output: [0, 0]
Explanation: No change in array as there are all 0s.
```

## Solution

**Language:** Python  
**Runtime:** 0.7 s  
**Memory:** N/A  
**Submitted:** 2026-12-26T14:04:38.113Z  

```py
class Solution:
	def pushZerosToEnd(self, arr: list[int]) -> None:
    	# code here
    	j=0
    	for i in range(len(arr)):
    	    if arr[i]!=0:
    	        arr[i],arr[j]=arr[j],arr[i]
    	        j+=1
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/move-all-zeroes-to-end-of-array0751/1)