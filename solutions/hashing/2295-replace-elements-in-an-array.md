---
id: 2295
title: "Replace Elements in an Array"
difficulty: Medium
topic: hashing
language: Java
leetcode: https://leetcode.com/problems/replace-elements-in-an-array/
solved: Dec 10, 2026, 15:25
---

# 2295. Replace Elements in an Array

Medium · Java · [LeetCode](https://leetcode.com/problems/replace-elements-in-an-array/)

**Solved:** Dec 10, 2026, 15:25 · **Runtime:** Beats 51.94%* · **Memory:** 142.36 MB

## Approach

The key stores the nums[i] and the value is the index.

When an element is replaced, we change the value in the array by retrieving the index of that value from the hashmap, then remove the respective key-value pair from the hashmap and add the new one.

## Solution

```java
class Solution {
    public int[] arrayChange(int[] nums, int[][] operations) {
        HashMap<Integer,Integer> map = new HashMap<>();
        int n = nums.length;
        int m = operations.length;
        for(int i = 0;i<n;i++){
            map.put(nums[i],i);
        }
        for(int[] op : operations){
            int i = map.get(op[0]);
            nums[i] = op[1];
            map.remove(op[0]);
            map.put(nums[i],i);
        }
        return nums;
    }
}
```
