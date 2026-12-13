---
id: 2554
title: "Maximum Number of Integers to Choose From a Range I"
difficulty: Medium
topic: greedy
language: Java
leetcode: https://leetcode.com/problems/maximum-number-of-integers-to-choose-from-a-range-i/
solved: Dec 10, 2026, 20:18
---

# 2554. Maximum Number of Integers to Choose From a Range I

Medium · Java · [LeetCode](https://leetcode.com/problems/maximum-number-of-integers-to-choose-from-a-range-i/)

**Solved:** Dec 10, 2026, 20:18 · **Runtime:** Beats 24.38%* · **Memory:** 47.90 MB

## Approach

(No notes written yet — add your own thoughts on this one.)

## Solution

```java
class Solution {
    public int maxCount(int[] banned, int n, int maxSum) {
        int count = 0;
        HashSet<Integer> set = new HashSet<>();
        for(int ban : banned){
            set.add(ban);
        }
        int sum = 0;
        for(int i = 1;i<=n;i++){
            if(!set.contains(i)){
                if(sum + i <= maxSum){
                    sum += i;
                    count++;
                }
            }
        }
        return count;
    }
}
```
