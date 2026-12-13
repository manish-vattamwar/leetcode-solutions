---
id: 3727
title: "Maximum Alternating Sum of Squares"
difficulty: Medium
topic: arrays
language: Java
leetcode: https://leetcode.com/problems/maximum-alternating-sum-of-squares/
solved: Oct 13, 2026, 22:31
---

# 3727. Maximum Alternating Sum of Squares

Medium · Java · [LeetCode](https://leetcode.com/problems/maximum-alternating-sum-of-squares/)

**Solved:** Oct 13, 2026, 22:31 · **Runtime:** Beats 38.73%* · **Memory:** 138.18 MB

## Approach

_No notes yet._

## Solution

```java
class Solution {
    public long maxAlternatingSum(int[] nums) {
        long sum = 0;
        int n = nums.length;
        for(int i = 0;i<n;i++){
            if(nums[i] < 0){
                nums[i] = -nums[i];
            }
        }
        Arrays.sort(nums);
        for(int i = 0;i<n/2;i++){
            sum += (long) nums[n - i - 1] * nums[n - i - 1] - nums[i] * nums[i];
        }
        return (n % 2 == 0) ? sum : sum + (long) nums[n/2] * nums[n/2];
    }
}
```
