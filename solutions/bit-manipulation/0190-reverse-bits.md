---
id: 190
title: "Reverse Bits"
difficulty: Easy
topic: bit-manipulation
language: Java
leetcode: https://leetcode.com/problems/reverse-bits/
solved: Oct 31, 2026, 22:49
---

# 190. Reverse Bits

Easy · Java · [LeetCode](https://leetcode.com/problems/reverse-bits/)

**Solved:** Oct 31, 2026, 22:49 · **Runtime:** Beats 65.91%* · **Memory:** 41.62 MB

## Approach

(No notes written yet — add your own thoughts on this one.)

## Solution

```java
class Solution {
    public int reverseBits(int n) {
        int[] bits = new int[32];
        for(int i = 0;i<32;i++){
            int rem = n % 2;
            bits[31 - i] = rem;
            n /= 2;
        }
        int ans = 0;
        for(int i = 0;i<32;i++){
            ans += bits[i] * (Math.pow(2,i));
        }
        return ans;
    }
}
```
