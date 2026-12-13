---
id: 231
title: "Power of Two"
difficulty: Easy
topic: bit-manipulation
language: Java
leetcode: https://leetcode.com/problems/power-of-two/
solved: Oct 31, 2026, 23:33
---

# 231. Power of Two

Easy · Java · [LeetCode](https://leetcode.com/problems/power-of-two/)

**Solved:** Oct 31, 2026, 23:33 · **Runtime:** Beats 97.47%* · **Memory:** 41.95 MB

## Approach

(No notes written yet — add your own thoughts on this one.)

## Solution

```java
class Solution {
    public boolean isPowerOfTwo(int n) {
        return n > 0 && (n & (n - 1)) == 0;
    }
}
```
