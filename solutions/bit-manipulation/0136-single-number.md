---
id: 136
title: "Single Number"
difficulty: Easy
topic: bit-manipulation
language: Java
leetcode: https://leetcode.com/problems/single-number/
solved: Oct 11, 2026, 14:03
---

# 136. Single Number

Easy · Java · [LeetCode](https://leetcode.com/problems/single-number/)

**Solved:** Oct 11, 2026, 14:03 · **Runtime:** Beats 99.95%* · **Memory:** 47.16 MB

## Approach

Since all the numbers except one come more than once, doing XOR will cancel them.

## Solution

```java
class Solution {
    public int singleNumber(int[] nums) {
        int x = nums[0];
        for(int i = 1;i<nums.length;i++){
            x ^= nums[i];
        }
        return x;
    }
}
```
