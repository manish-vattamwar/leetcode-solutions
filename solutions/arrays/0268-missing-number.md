---
id: 268
title: "Missing Number"
difficulty: Easy
topic: arrays
language: Java
leetcode: https://leetcode.com/problems/missing-number/
solved: Sep 27, 2026, 15:13
---

# 268. Missing Number

Easy · Java · [LeetCode](https://leetcode.com/problems/missing-number/)

**Solved:** Sep 27, 2026, 15:13 · **Runtime:** Beats 100.00%* · **Memory:** 47.14 MB

## Approach

Using a boolean array to mark which numbers appeared, since we know the range is fixed (0 to n).

Alternative: use the summation formula n*(n+1)/2 and subtract the actual sum of the array — avoids the extra array entirely.

## Solution

```java
class Solution {
    public int missingNumber(int[] nums) {
        boolean[] arr = new boolean[nums.length+1];
        for(int i:nums){
            arr[i] = true;
        }
        int ans = 0;
        for(int i = 0;i<arr.length;i++){
            if(!arr[i]){
                ans = i;
            }
        }
        return ans;
    }
}
```
