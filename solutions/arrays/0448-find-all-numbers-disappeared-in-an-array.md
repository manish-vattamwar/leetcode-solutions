---
id: 448
title: "Find All Numbers Disappeared in an Array"
difficulty: Easy
topic: arrays
language: Java
leetcode: https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array/
solved: Sep 27, 2026, 15:44
---

# 448. Find All Numbers Disappeared in an Array

Easy · Java · [LeetCode](https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array/)

**Solved:** Sep 27, 2026, 15:44 · **Runtime:** Beats —* · **Memory:** —

## Approach

Didn't get this one myself — needed to think more and I would've reached it. Should revisit this pattern (in-place marking via sign flip) before it comes up again.

Core idea: treat each value as an index (value - 1), and flip the sign at that index to mark 'this value exists'. Whatever index is still positive at the end = a missing value.

Mistake I made: turned numbers negative but forgot to un-negate them while computing temp on a later pass — fixed by wrapping with Math.abs().

## Solution

```java
class Solution {
    public List<Integer> findDisappearedNumbers(int[] nums) {
        // we have to change the sign of the indices of the numbers we have,
        // so the index with a positive number left over is the one not present
        List<Integer> list = new ArrayList<>();
        for(int i=0;i<nums.length;i++){
            int temp = Math.abs(nums[i]) - 1;
            if(nums[temp] > 0){
                nums[temp] *= -1;
            }
        }
        for(int i=0;i<nums.length;i++){
            if(nums[i] > 0){
                list.add(i+1);
            }
        }
        return list;
    }
}
```
