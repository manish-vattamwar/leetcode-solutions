---
id: 66
title: "Plus One"
difficulty: Easy
topic: arrays
language: Java
leetcode: https://leetcode.com/problems/plus-one/
solved: Nov 04, 2026, 09:47
---

# 66. Plus One

Easy · Java · [LeetCode](https://leetcode.com/problems/plus-one/)

**Solved:** Nov 04, 2026, 09:47 · **Runtime:** Beats 100.00%* · **Memory:** 43.12 MB

## Approach

Last digit isn't 9: add one to it and return.

All digits are 9: the answer has n+1 digits, so return a new array of length n+1 with ans[0] = 1.

Otherwise: set the trailing 9s to 0 from the back, then add one to the first digit that isn't 9.

## Solution

```java
class Solution {
    public int[] plusOne(int[] digits) {
        int n = digits.length;
        if(digits[n - 1] != 9){
            digits[n - 1]++;
            return digits;
        }
        boolean all = true;
        for(int i : digits){
            if(i != 9){
                all = false;
                break;
            }
        }
        if(all){
            int[] ans = new int[n+1];
            ans[0] = 1;
            return ans;
        }
        for(int i = n - 1;i>=0;i--){
            if(digits[i] + 1 == 10){
                digits[i] = 0;
            }else{
                digits[i]++;
                break;
            }
        }
        return digits;
    }
}
```
