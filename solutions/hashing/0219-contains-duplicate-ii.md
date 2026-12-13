---
id: 219
title: "Contains Duplicate II"
difficulty: Easy
topic: hashing
language: Java
leetcode: https://leetcode.com/problems/contains-duplicate-ii/
solved: Oct 10, 2026, 15:16
---

# 219. Contains Duplicate II

Easy · Java · [LeetCode](https://leetcode.com/problems/contains-duplicate-ii/)

**Solved:** Oct 10, 2026, 15:16 · **Runtime:** Beats 61.69%* · **Memory:** 124.87 MB

## Approach

(No notes written yet — add your own thoughts on this one.)

## Solution

```java
class Solution {
    public boolean containsNearbyDuplicate(int[] nums, int k) {
        HashMap<Integer,Integer> map = new HashMap<>();
        for(int i = 0;i<nums.length;i++){
            if(map.containsKey(nums[i])){
                int diff = map.get(nums[i]) - i;
                if(Math.abs(diff) <= k){
                    return true;
                }else{
                    map.put(nums[i],i);
                }
            }else{
                map.put(nums[i],i);
            }
        }
        return false;
    }
}
```
