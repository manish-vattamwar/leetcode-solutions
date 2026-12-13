---
id: 3105
title: "Longest Strictly Increasing or Strictly Decreasing Subarray"
difficulty: Easy
topic: arrays
language: Java
leetcode: https://leetcode.com/problems/longest-strictly-increasing-or-strictly-decreasing-subarray/
solved: Nov 12, 2026, 21:46
---

# 3105. Longest Strictly Increasing or Strictly Decreasing Subarray

Easy · Java · [LeetCode](https://leetcode.com/problems/longest-strictly-increasing-or-strictly-decreasing-subarray/)

**Solved:** Nov 12, 2026, 21:46 · **Runtime:** Beats 98.38%* · **Memory:** 43.65 MB

## Approach

Since the constraints were small, I didn't use much logic and just brute-forced it.

It can be done better in one pass by increasing the up and down streaks while maintaining each other.

## Solution

```java
class Solution {
    public int longestMonotonicSubarray(int[] nums) {
        int max = 1;
        int n = nums.length;
        for(int i = 0;i<n;i++){
            int j = i;
            while(j < n-1 && nums[j] < nums[j+1]){
                j++;
            }
            max = Math.max(j - i + 1,max);
        }
        for(int i = 0;i<n;i++){
            int j = i;
            while(j < n-1 && nums[j] > nums[j+1]){
                j++;
            }
            max = Math.max(j - i + 1,max);
        }
        return max;
    }
}
```
