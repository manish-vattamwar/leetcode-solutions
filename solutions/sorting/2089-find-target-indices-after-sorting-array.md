---
id: 2089
title: "Find Target Indices After Sorting Array"
difficulty: Easy
topic: sorting
language: Java
leetcode: https://leetcode.com/problems/find-target-indices-after-sorting-array/
solved: Oct 19, 2026, 20:18
---

# 2089. Find Target Indices After Sorting Array

Easy · Java · [LeetCode](https://leetcode.com/problems/find-target-indices-after-sorting-array/)

**Solved:** Oct 19, 2026, 20:18 · **Runtime:** Beats 82.77%* · **Memory:** 44.10 MB

## Approach

(No notes written yet — add your own thoughts on this one.)

## Solution

```java
class Solution {
    public List<Integer> targetIndices(int[] nums, int target) {
        int count = 0;
        int hit = 0;
        List<Integer> ans = new ArrayList<>();
        for(int num:nums){
            if(num < target){
                count++;
            }
            if(num == target){
                hit++;
            }
        }
        for(int i = 0;i<hit;i++){
            ans.add(count + i);
        }
        return ans;
    }
}
```
