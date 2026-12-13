---
id: 2824
title: "Count Pairs Whose Sum is Less than Target"
difficulty: Easy
topic: two-pointers
language: Java
leetcode: https://leetcode.com/problems/count-pairs-whose-sum-is-less-than-target/
solved: Oct 02, 2026, 14:06
---

# 2824. Count Pairs Whose Sum is Less than Target

Easy · Java · [LeetCode](https://leetcode.com/problems/count-pairs-whose-sum-is-less-than-target/)

**Solved:** Oct 02, 2026, 14:06 · **Runtime:** Beats 48.37%* · **Memory:** 44.40 MB

## Approach

(No notes written yet — add your own thoughts on this one.)

## Solution

```java
class Solution {
    public int countPairs(List<Integer> nums, int target) {
        int count = 0;
        int n = nums.size();
        int l = 0;
        int r = n-1;
        Collections.sort(nums);
        while(l<r){
            if(nums.get(l) + nums.get(r) >= target){
                r--;
            }else{
                count += r - l;
                l++;
            }
        }
        return count;
    }
}
```
