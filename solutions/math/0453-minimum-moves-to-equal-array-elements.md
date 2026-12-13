---
id: 453
title: "Minimum Moves to Equal Array Elements"
difficulty: Medium
topic: math
language: Java
leetcode: https://leetcode.com/problems/minimum-moves-to-equal-array-elements/
solved: Nov 01, 2026, 16:29
---

# 453. Minimum Moves to Equal Array Elements

Medium · Java · [LeetCode](https://leetcode.com/problems/minimum-moves-to-equal-array-elements/)

**Solved:** Nov 01, 2026, 16:29 · **Runtime:** Beats 94.49%* · **Memory:** 46.31 MB

## Approach

(No notes written yet — add your own thoughts on this one.)

## Solution

```java
// Approach 1: sort, then add up the gaps from the smallest
class Solution {
    public int minMoves(int[] nums) {
        Arrays.sort(nums);
        int moves = 0;
        for(int i = 1;i<nums.length;i++){
            moves += nums[i] - nums[0];
        }
        return moves;
    }
}
// Approach 2: find the min, then add up each gap from it
class Solution {
    public int minMoves(int[] nums) {
        int min = nums[0];
        for(int i : nums){
            if(i < min){
                min = i;
            }
        }
        int moves = 0;
        for(int i = 0;i<nums.length;i++){
            moves += nums[i] - min;
        }
        return moves;
    }
}
// Approach 3 (accepted submission): single pass, sum - min*n
class Solution {
    public int minMoves(int[] nums) {
        int min = nums[0];
        int sum = 0;
        for(int i : nums){
            sum += i;
            if(i < min){
                min = i;
            }
        }
        return sum - min*nums.length;
    }
}
```
