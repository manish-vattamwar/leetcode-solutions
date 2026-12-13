---
id: 2913
title: "Subarrays Distinct Element Sum of Squares I"
difficulty: Easy
topic: hashing
language: Java
leetcode: https://leetcode.com/problems/subarrays-distinct-element-sum-of-squares-i/
solved: Oct 15, 2026, 14:39
---

# 2913. Subarrays Distinct Element Sum of Squares I

Easy · Java · [LeetCode](https://leetcode.com/problems/subarrays-distinct-element-sum-of-squares-i/)

**Solved:** Oct 15, 2026, 14:39 · **Runtime:** Beats 45.25%* · **Memory:** 46.35 MB

## Approach

_No notes yet._

## Solution

```java
class Solution {
    public int sumCounts(List<Integer> nums) {
        int n = nums.size();
        int sum = n;
        for(int i = 0;i<n-1;i++){
            HashSet<Integer> set = new HashSet<>();
            set.add(nums.get(i));
            for(int j = i+1;j<n;j++){
                set.add(nums.get(j));
                sum += set.size() * set.size();
            }
        }
        return sum;
    }
}
```
