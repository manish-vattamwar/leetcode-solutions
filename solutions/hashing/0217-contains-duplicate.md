---
id: 217
title: "Contains Duplicate"
difficulty: Easy
topic: hashing
language: Java
leetcode: https://leetcode.com/problems/contains-duplicate/
solved: Sep 27, 2026, 15:17
---

# 217. Contains Duplicate

Easy · Java · [LeetCode](https://leetcode.com/problems/contains-duplicate/)

**Solved:** Sep 27, 2026, 15:17 · **Runtime:** Beats 72.24%* · **Memory:** 44.52 MB

## Approach

Using a set since duplicates can't be stored in a HashSet — first repeat means an instant true.

Could have also checked using !set.add(i) — add() returns false if the value was already present, so that's a one-liner version of the same idea.

Could have used index multiplying to find the duplicate number

## Solution

```java
class Solution {
    public boolean containsDuplicate(int[] nums) {
        HashSet<Integer> set = new HashSet<>();
        for(int i:nums){
            if(set.contains(i)){
                return true;
            }
            else{
                set.add(i);
            }
        }
        return false;
    }
}
```
