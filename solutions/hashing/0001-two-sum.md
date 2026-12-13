---
id: 1
title: "Two Sum"
difficulty: Easy
topic: hashing
language: Java
leetcode: https://leetcode.com/problems/two-sum/
solved: Sep 27, 2026, 16:02
---

# 1. Two Sum

Easy · Java · [LeetCode](https://leetcode.com/problems/two-sum/)

**Solved:** Sep 27, 2026, 16:02 · **Runtime:** Beats —* · **Memory:** —

## Approach

First attempt: added all elements into the map as nums[i] -> i, then searched afterward. Problem: with duplicates, the later occurrence overwrites the value for an existing key, so I could lose an earlier index I needed.

Fix: check-then-insert in the same pass. Look up (target - nums[i]) BEFORE inserting nums[i]. That way there's no duplicate-key overwrite issue, since I only ever add a key once I've already checked for its complement.

## Solution

```java
class Solution {
    public int[] twoSum(int[] nums, int target) {
        HashMap<Integer,Integer> map = new HashMap<>();
        int[] ans = new int[2];
        for(int i = 0;i<nums.length;i++){
            if(map.containsKey(target - nums[i])){
                ans[0] = i;
                ans[1] = map.get(target - nums[i]);
                break;
            }
            map.put(nums[i],i);
        }
        return ans;
    }
}
```
