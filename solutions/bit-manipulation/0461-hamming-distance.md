---
id: 461
title: "Hamming Distance"
difficulty: Easy
topic: bit-manipulation
language: Java
leetcode: https://leetcode.com/problems/hamming-distance/
solved: —
---

# 461. Hamming Distance

Easy · Java · [LeetCode](https://leetcode.com/problems/hamming-distance/)

**Solved:** — · **Runtime:** — · **Memory:** —

## Approach

(No notes written yet — add your own thoughts on this one.)

## Solution

```java
class Solution {
    public int hammingDistance(int x, int y) {
        int xor = x ^ y;
        int count = 0;
        while(xor != 0){
            xor = xor & (xor - 1);
            count++;
        }
        return count;
    }
}
```
