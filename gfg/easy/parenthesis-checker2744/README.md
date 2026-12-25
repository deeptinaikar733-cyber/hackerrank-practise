# Parenthesis Checker

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a string **s**, composed of different combinations of '(', ')', '{', '}', '[', ']'. Determine whether the Expression is balanced or not. An expression is balanced if:

- Each opening bracket has a corresponding closing bracket of the same type.
- Opening brackets must be closed in the correct order.

 **Examples :** 

```
Input: s = "[{()}]"
Output: true
Explanation: All the brackets are well-formed.
``` ```
Input: s = "[()()]{}"
Output: true
Explanation: All the brackets are well-formed.

``` ```
Input: s = "([]"
Output: false
Explanation: The expression is not balanced as there is a missing ')' at the end.

``` ```
Input: s = "([{]})"
Output: false
Explanation: The expression is not balanced as there is a closing ']' before the closing '}'.
```

## Solution

**Language:** Python  
**Runtime:** 0.12 s  
**Memory:** N/A  
**Submitted:** 2026-12-25T10:40:30.980Z  

```py
class Solution:
    def isBalanced(self, s: str) -> bool:
        l = []

        for i in s:
            if i == '(' or i == '{' or i == '[':
                l.append(i)

            elif len(l) != 0 and i == ')' and l[-1] == '(':
                l.pop()

            elif len(l) != 0 and i == '}' and l[-1] == '{':
                l.pop()

            elif len(l) != 0 and i == ']' and l[-1] == '[':
                l.pop()

            else:
                return False

        return len(l) == 0
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/parenthesis-checker2744/1)