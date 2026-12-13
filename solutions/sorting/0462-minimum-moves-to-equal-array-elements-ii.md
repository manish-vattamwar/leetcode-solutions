---
id: 462
title: "Minimum Moves to Equal Array Elements II"
difficulty: Medium
topic: sorting
language: Java
leetcode: https://leetcode.com/problems/minimum-moves-to-equal-array-elements-ii/
solved: Nov 02, 2026, 17:46
---

# 462. Minimum Moves to Equal Array Elements II

Medium · Java · [LeetCode](https://leetcode.com/problems/minimum-moves-to-equal-array-elements-ii/)

**Solved:** Nov 02, 2026, 17:46 · **Runtime:** Beats 83.76%* · **Memory:** 46.52 MB

## Approach

First intuition: make every element equal to the mid value of min and max. Wrong for cases like [1,1,1,10]. Next idea: pick the target so the elements on its left don't increase the differences on the right, and vice versa. That leads to the median.

Approach: sort, find the median (handle odd and even lengths), sum the absolute differences.

## Solution

```java
class Solution {
    public int minMoves2(int[] nums) {
        Arrays.sort(nums);
        int n = nums.length;
        int median = 0;
        int moves = 0;
        if(n%2 != 0){
            median = nums[(n+1)/2 - 1];
        }else{
            median = (nums[n/2 - 1] + nums[(n/2)]) / 2;
        }
        for(int i : nums){
            moves += Math.abs(median - i);
        }
        return moves;
    }
}
```
