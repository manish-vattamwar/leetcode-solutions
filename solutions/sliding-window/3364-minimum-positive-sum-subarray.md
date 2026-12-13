---
id: 3364
title: "Minimum Positive Sum Subarray"
difficulty: Easy
topic: sliding-window
language: Java
leetcode: https://leetcode.com/problems/minimum-positive-sum-subarray/
solved: Nov 14, 2026, 19:26
---

# 3364. Minimum Positive Sum Subarray

Easy · Java · [LeetCode](https://leetcode.com/problems/minimum-positive-sum-subarray/)

**Solved:** Nov 14, 2026, 19:26 · **Runtime:** Beats 95.92%* · **Memory:** 46.09 MB

## Approach

making a prefix sum

## Solution

```java
class Solution {
    public int minimumSumSubarray(List<Integer> nums, int l, int r) {
        // making a prefix sum
        int n = nums.size();
        int[] pre = new int[n+1];
        pre[0] = 0;
        for(int i = 1;i<=n;i++){
            pre[i] = pre[i - 1] + nums.get(i - 1);
        }
        int min = Integer.MAX_VALUE;
        boolean flag = false;
        for(int i = 0;i<n;i++){
            for(int j = l;j<=r;j++){
                if((i + j) <= n && pre[i+j] - pre[i] > 0){
                    flag = true;
                    min = Math.min(min,pre[i+j] - pre[i]);
                }
            }
        }
        return (flag) ? min : -1;
    }
}
```
