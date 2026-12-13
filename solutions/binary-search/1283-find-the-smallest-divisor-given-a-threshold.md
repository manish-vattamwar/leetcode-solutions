---
id: 1283
title: "Find the smallest divisor Given a Threshold"
difficulty: Medium
topic: binary-search
language: Java
leetcode: https://leetcode.com/problems/find-the-smallest-divisor-given-a-threshold/
solved: YYYY-MM-DD
---

# 1283. Find the smallest divisor Given a Threshold

Medium · Java · [LeetCode](https://leetcode.com/problems/find-the-smallest-divisor-given-a-threshold/)

**Solved:** 2026-12-13 · **Runtime:** — · **Memory:** —

## Approach

binary search from 1 to the maximum number from the array and then find the smallest divisor.

## Solution

```java
class Solution {
    public int smallestDivisor(int[] nums, int threshold) {
        int low = 1;
        int high = 0;

        for (int num : nums) {
            high = Math.max(high, num);
        }

        int ans = high;

        while (low <= high) {
            int mid = low + (high - low) / 2;
            long sum = 0;

            for (int num : nums) {
                sum += (num + mid - 1) / mid;
            }

            if (sum <= threshold) {
                ans = mid;
                high = mid - 1;
            } else {
                low = mid + 1;
            }
        }

        return ans;
    }
}
```
