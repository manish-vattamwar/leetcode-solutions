---
id: 2256
title: "Minimum Average Difference"
difficulty: Medium
topic: arrays
language: Java
leetcode: https://leetcode.com/problems/minimum-average-difference/
solved: Dec 09, 2026, 20:29
---

# 2256. Minimum Average Difference

Medium · Java · [LeetCode](https://leetcode.com/problems/minimum-average-difference/)

**Solved:** Dec 09, 2026, 20:29 · **Runtime:** Beats 19.53%* · **Memory:** 91.80 MB

## Approach

(No notes written yet — add your own thoughts on this one.)

## Solution

```java
class Solution {
    public int minimumAverageDifference(int[] nums) {
        long sum = 0;
        for(int num : nums){
            sum += num;
        }
        int n = nums.length;
        long min = Long.MAX_VALUE;
        int min_idx = n;
        long run_sum = 0;
        for(int i = 0;i<n;i++){
            sum -= nums[i];
            long avg2 = 0;
            if(n - i - 1 == 0){
                avg2 = 0;
            }else{
                avg2 = (sum)/(n - i - 1);
            }
            run_sum += nums[i];
            long avg1 = run_sum / (i+1);
            long diff = Math.abs(avg1 - avg2);
            if(diff < min){
                min_idx = i;
                min = diff;
            }
        }
        return min_idx;
    }
}
```
