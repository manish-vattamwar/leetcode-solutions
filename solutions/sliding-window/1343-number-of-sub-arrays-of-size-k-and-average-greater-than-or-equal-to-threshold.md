---
id: 1343
title: "Number of Sub-arrays of Size K and Average Greater than or Equal to Threshold"
difficulty: Medium
topic: sliding-window
language: Java
leetcode: https://leetcode.com/problems/number-of-sub-arrays-of-size-k-and-average-greater-than-or-equal-to-threshold/
solved: Dec 11, 2026, 14:57
---

# 1343. Number of Sub-arrays of Size K and Average Greater than or Equal to Threshold

Medium · Java · [LeetCode](https://leetcode.com/problems/number-of-sub-arrays-of-size-k-and-average-greater-than-or-equal-to-threshold/)

**Solved:** Dec 11, 2026, 14:57 · **Runtime:** Beats 94.39%* · **Memory:** 71.23 MB

## Approach

(No notes written yet — add your own thoughts on this one.)

## Solution

```java
class Solution {
    public int numOfSubarrays(int[] arr, int k, int threshold) {
        int count = 0;
        int sum = 0;
        int n = arr.length;
        for(int i = 0;i<k;i++){
            sum += arr[i];
        }
        if(sum / k >= threshold){
            count++;
        }
        for(int i = k;i<n;i++){
            sum = sum - arr[i-k]+arr[i];
            if(sum / k >= threshold){
                count++;
            }
        }
        return count;
    }
}
```
