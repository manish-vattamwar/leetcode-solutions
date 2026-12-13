---
id: 1903
title: "Largest Odd Number in String"
difficulty: Easy
topic: strings
language: Java
leetcode: https://leetcode.com/problems/largest-odd-number-in-string/
solved: Nov 04, 2026, 22:35
---

# 1903. Largest Odd Number in String

Easy · Java · [LeetCode](https://leetcode.com/problems/largest-odd-number-in-string/)

**Solved:** Nov 04, 2026, 22:35 · **Runtime:** Beats 99.85%* · **Memory:** 46.84 MB

## Approach

Intuition: find the odd digit from the end, since it leads to the biggest odd number.

Approach: iterate from the end of the string for the first odd occurrence, then return the substring from 0 to the current index.

Complexity: time O(N), space O(N).

## Solution

```java
class Solution {
    public String largestOddNumber(String num) {
        String ans = "";
        int n = num.length();
        for(int i = n - 1;i>=0;i--){
            if((num.charAt(i) - '0') % 2 != 0){
                ans = num.substring(0,i+1);
                break;
            }
        }
        return ans;
    }
}
```
