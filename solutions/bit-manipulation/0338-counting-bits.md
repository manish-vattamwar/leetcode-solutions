---
id: 338
title: "Counting Bits"
difficulty: Easy
topic: bit-manipulation
language: Java
leetcode: https://leetcode.com/problems/counting-bits/
solved: Nov 01, 2026, 00:22
---

# 338. Counting Bits

Easy · Java · [LeetCode](https://leetcode.com/problems/counting-bits/)

**Solved:** Nov 01, 2026, 00:22 · **Runtime:** Beats 26.44%* · **Memory:** 48.27 MB

## Approach

(No notes written yet — add your own thoughts on this one.)

## Solution

```java
class Solution {
    public int[] countBits(int n) {
        int[] arr = new int[n+1];
        for(int i = 0;i<n+1;i++){
            arr[i] = countOnes(i);
        }
        return arr;
    }
    public static int countOnes(int n){
        int count = 0;
        while(n != 0){
            n = n & (n - 1);
            count++;
        }
        return count;
    }
}
```
