---
id: 3903
title: "Smallest Stable Index I"
difficulty: Easy
topic: arrays
language: Java
leetcode: https://leetcode.com/problems/smallest-stable-index-i/
solved: Oct 08, 2026, 17:56
---

# 3903. Smallest Stable Index I

Easy · Java · [LeetCode](https://leetcode.com/problems/smallest-stable-index-i/)

**Solved:** Oct 08, 2026, 17:56 · **Runtime:** Beats 99.38%* · **Memory:** 46.30 MB

## Approach

No notes added yet.

## Solution

```java
class Solution {
    public int firstStableIndex(int[] nums, int k) {
        int n = nums.length;
        int[] min = new int[n];
        min[n-1] = nums[n-1];
        for(int i = n-2;i>=0;i--){
            if(nums[i] < min[i+1]){
                min[i] = nums[i];
            }else{
                min[i] = min[i+1];
            }
        }
        int max = nums[0];
        for(int i = 0;i<n;i++){
            if(nums[i] > max){
                max = nums[i];
            }
            int diff = max - min[i];
            if(diff <= k){
                return i;
            }
        }
        return -1;
    }
}
```
