---
id: 1389
title: "Create Target Array in the Given Order"
difficulty: Easy
topic: arrays
language: Java
leetcode: https://leetcode.com/problems/create-target-array-in-the-given-order/
solved: Oct 02, 2026, 15:34
---

# 1389. Create Target Array in the Given Order

Easy · Java · [LeetCode](https://leetcode.com/problems/create-target-array-in-the-given-order/)

**Solved:** Oct 02, 2026, 15:34 · **Runtime:** Beats 17.57%* · **Memory:** 43.46 MB

## Approach

(No notes written yet — add your own thoughts on this one.)

## Solution

```java
class Solution {
    public int[] createTargetArray(int[] nums, int[] index) {
        int n = nums.length;
        int[] ans = new int[n];
        List<Integer> list = new LinkedList<>();
        for(int i = 0;i<n;i++){
            list.add(index[i],nums[i]);
        }
        for(int i = 0;i<n;i++){
            ans[i] = list.get(i);
        }
        return ans;
    }
}
```
