---
id: 2965
title: "Find Missing and Repeated Values"
difficulty: Easy
topic: arrays
language: Java
leetcode: https://leetcode.com/problems/find-missing-and-repeated-values/
solved: Oct 02, 2026, 15:55
---

# 2965. Find Missing and Repeated Values

Easy · Java · [LeetCode](https://leetcode.com/problems/find-missing-and-repeated-values/)

**Solved:** Oct 02, 2026, 15:55 · **Runtime:** Beats 42.53%* · **Memory:** 47.38 MB

## Approach

Hashset for the duplicate number and sum for the missing number.

## Solution

```java
class Solution {
    public int[] findMissingAndRepeatedValues(int[][] grid) {
        int n = grid.length;
        int[] ans = new int[2];
        int sum = 0;
        HashSet<Integer> set = new HashSet<>();
        for(int[] arr:grid){
            for(int i:arr){
                if(set.contains(i)){
                    ans[0] = i;
                }else{
                    set.add(i);
                    sum += i;
                }
            }
        }
        int m = n*n;
        ans[1] = (m * ( m + 1 )) / 2 - sum;
        return ans;
    }
}
```
