---
id: 191
title: "Number of 1 Bits"
difficulty: Easy
topic: bit-manipulation
language: Java
leetcode: https://leetcode.com/problems/number-of-1-bits/
solved: Oct 31, 2026, 23:41
---

# 191. Number of 1 Bits

Easy · Java · [LeetCode](https://leetcode.com/problems/number-of-1-bits/)

**Solved:** Oct 31, 2026, 23:41 · **Runtime:** Beats 45.37%* · **Memory:** 41.80 MB

## Approach

(No notes written yet — add your own thoughts on this one.)

## Solution

```java
class Solution {
    public int hammingWeight(int n) {
        int count = 0;
        while(n != 0){
            n = n & (n - 1);
            count++;
        }
        return count;
    }
}
```
