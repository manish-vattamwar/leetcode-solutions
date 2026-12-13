---
id: 977
title: "Squares of a Sorted Array"
difficulty: Easy
topic: two-pointers
language: Java
leetcode: https://leetcode.com/problems/squares-of-a-sorted-array/
solved: Sep 29, 2026, 17:16
---

# 977. Squares of a Sorted Array

Easy · Java · [LeetCode](https://leetcode.com/problems/squares-of-a-sorted-array/)

**Solved:** Sep 29, 2026, 17:16 · **Runtime:** Beats 100.00%* · **Memory:** 47.27 MB

## Approach

Array acts queue and two pointers to input the max one into the queue.

## Solution

```java
class Solution {
    public int[] sortedSquares(int[] nums) {
        int n = nums.length;
        int[] ans = new int[nums.length];
        int l = 0,r = n-1,i = n-1;
        while(l<=r){
            if(Math.abs(nums[l]) > Math.abs(nums[r])){
                ans[i] = nums[l] * nums[l];
                l++;
            }else{
                ans[i] = nums[r] * nums[r];
                r--;
            }
            i--;
        }
        return ans;
    }
}
```
