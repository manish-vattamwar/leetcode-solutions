---
id: 1365
title: "How Many Numbers Are Smaller Than the Current Number"
difficulty: Easy
topic: arrays
language: Java
leetcode: https://leetcode.com/problems/how-many-numbers-are-smaller-than-the-current-number/
solved: Sep 27, 2026, 16:31
---

# 1365. How Many Numbers Are Smaller Than the Current Number

Easy · Java · [LeetCode](https://leetcode.com/problems/how-many-numbers-are-smaller-than-the-current-number/)

**Solved:** Sep 27, 2026, 16:31 · **Runtime:** Beats 99.86%* · **Memory:** 45.72 MB

## Approach

Using a frequency array (fre) to count how many times each value 0-100 appears — this works because the constraint caps values at 100.

Then a prefix-sum array (pre) tracks the running total of frequencies BEFORE the current value — pre[x] = how many numbers are strictly less than x.

This is O(N) overall. Could also have used a HashMap<value, firstIndexAfterSort> after sorting, mapping each element to its first index in sorted order — but that's O(N log N) because of the sort, so slower than the counting approach.

## Solution

```java
class Solution {
    public int[] smallerNumbersThanCurrent(int[] nums) {
        int[] fre = new int[101];
        int[] pre = new int[101];
        int[] ans = new int[nums.length];
        for(int i:nums){
            fre[i]++;
        }
        for(int i = 1;i<101;i++){
            pre[i] = pre[i-1] + fre[i-1];
        }
        for(int i=0;i<nums.length;i++){
            ans[i] = pre[nums[i]];
        }
        return ans;
    }
}
```
