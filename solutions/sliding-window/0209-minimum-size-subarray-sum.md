---
id: 209
title: "Minimum Size Subarray Sum"
difficulty: Medium
topic: sliding-window
language: Java
leetcode: https://leetcode.com/problems/minimum-size-subarray-sum/
solved: Oct 11, 2026, 13:58
---

# 209. Minimum Size Subarray Sum

Medium · Java · [LeetCode](https://leetcode.com/problems/minimum-size-subarray-sum/)

**Solved:** Oct 11, 2026, 13:58 · **Runtime:** Beats 99.81%* · **Memory:** 69.24 MB

## Approach

(No notes written yet — add your own thoughts on this one.)

## Solution

```java
class Solution {
    public int minSubArrayLen(int target, int[] nums) {
        int n = nums.length;
        int min = n+1;
        int l = 0;
        int sum = 0;
        for(int r = 0;r<n;r++){
            sum += nums[r];
            while(sum >= target){
                min = Math.min(min,r-l+1);
                sum -= nums[l];
                l++;
            }
        }
        if(min == n+1){
            return 0;
        }
        return min;
    }
}
```
