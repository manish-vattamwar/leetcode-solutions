---
id: 1385
title: "Find the Distance Value Between Two Arrays"
difficulty: Easy
topic: arrays
language: Java
leetcode: https://leetcode.com/problems/find-the-distance-value-between-two-arrays/
solved: Nov 05, 2026, 17:44
---

# 1385. Find the Distance Value Between Two Arrays

Easy · Java · [LeetCode](https://leetcode.com/problems/find-the-distance-value-between-two-arrays/)

**Solved:** Nov 05, 2026, 17:44 · **Runtime:** Beats 98.63%* · **Memory:** 45.83 MB

## Approach

_No notes yet._

## Solution

```java
class Solution {
    public int findTheDistanceValue(int[] arr1, int[] arr2, int d) {
        int n1 = arr1.length;
        int n2 = arr2.length;
        int count = 0;
        for(int i = 0;i<n1;i++){
            for(int j = 0;j<n2;j++){
                if(Math.abs(arr1[i] - arr2[j]) <= d){
                    count++;
                    break;
                }
            }
        }
        return n1 - count;
    }
}
```
