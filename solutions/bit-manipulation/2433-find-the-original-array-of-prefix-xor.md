---
id: 2433
title: "Find The Original Array of Prefix Xor"
difficulty: Medium
topic: bit-manipulation
language: Java
leetcode: https://leetcode.com/problems/find-the-original-array-of-prefix-xor/
solved: Oct 02, 2026, 13:46
---

# 2433. Find The Original Array of Prefix Xor

Medium · Java · [LeetCode](https://leetcode.com/problems/find-the-original-array-of-prefix-xor/)

**Solved:** Oct 02, 2026, 13:46 · **Runtime:** Beats 92.96%* · **Memory:** 108.52 MB

## Approach

// x^x = 0

// x^0 = x(below)

// x^y = z(by xoring both sides)

// y = z^x

## Solution

```java
class Solution {
    public int[] findArray(int[] pref) {
        int n = pref.length;
        int[] ans = new int[n];
        ans[0] = pref[0];
        for(int i = 1;i<n;i++){
            ans[i] = pref[i-1] ^ pref[i];
        }
        return ans;
    }
}
```
