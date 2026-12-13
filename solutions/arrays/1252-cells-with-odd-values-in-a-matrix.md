---
id: 1252
title: "Cells with Odd Values in a Matrix"
difficulty: Easy
topic: arrays
language: Java
leetcode: https://leetcode.com/problems/cells-with-odd-values-in-a-matrix/
solved: Oct 28, 2026, 15:09
---

# 1252. Cells with Odd Values in a Matrix

Easy · Java · [LeetCode](https://leetcode.com/problems/cells-with-odd-values-in-a-matrix/)

**Solved:** Oct 28, 2026, 15:09 · **Runtime:** Beats 86.50%* · **Memory:** 42.62 MB

## Approach

(No notes written yet — add your own thoughts on this one.)

## Solution

```java
class Solution {
    public int oddCells(int m, int n, int[][] indices) {
        int count = 0;
        int[] rows = new int[m];
        int[] cols = new int[n];
        for(int[] arr : indices){
            rows[arr[0]]++;
            cols[arr[1]]++;
        }
        for(int i = 0;i<m;i++){
            for(int j = 0;j<n;j++){
                if((rows[i] + cols[j])%2 != 0){
                    count++;
                }
            }
        }
        return count;
    }
}
```
