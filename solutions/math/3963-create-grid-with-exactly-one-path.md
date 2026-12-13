---
id: 3963
title: "Create Grid With Exactly One Path"
difficulty: Easy
topic: math
language: Java
leetcode: https://leetcode.com/problems/create-grid-with-exactly-one-path/
solved: Oct 27, 2026, 22:34
---

# 3963. Create Grid With Exactly One Path

Easy · Java · [LeetCode](https://leetcode.com/problems/create-grid-with-exactly-one-path/)

**Solved:** Oct 27, 2026, 22:34 · **Runtime:** Beats 56.59%* · **Memory:** 45.99 MB

## Approach

(No notes written yet — add your own thoughts on this one.)

## Solution

```java
class Solution {
    public String[] createGrid(int m, int n) {
        String[] res = new String[m];
        char[][] chars = new char[m][n];
        for(int i = 0;i<n;i++){
            chars[0][i] = '.';
        }
        for(int i = 0;i<m;i++){
            chars[i][n-1] = '.';
        }
        for(int i = 1;i<m;i++){
            for(int j = 0;j<n-1;j++){
                chars[i][j] = '#';
            }
        }
        int i = 0;
        for(char[] arr:chars){
            res[i++] = String.valueOf(arr);
        }
        return res;
    }
}
```
