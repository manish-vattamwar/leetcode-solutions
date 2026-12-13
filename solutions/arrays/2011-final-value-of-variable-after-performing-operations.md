---
id: 2011
title: "Final Value of Variable After Performing Operations"
difficulty: Easy
topic: arrays
language: Java
leetcode: https://leetcode.com/problems/final-value-of-variable-after-performing-operations/
solved: Sep 27, 2026, 16:11
---

# 2011. Final Value of Variable After Performing Operations

Easy · Java · [LeetCode](https://leetcode.com/problems/final-value-of-variable-after-performing-operations/)

**Solved:** Sep 27, 2026, 16:11 · **Runtime:** Beats 72.24%* · **Memory:** 44.52 MB

## Approach

Could've used one variable to inc/dec directly, but I counted increments and decrements separately instead — order doesn't matter for the final result.

cp - cn is always correct regardless of order. Note: cn - cp would NOT be correct since the sign flips — worth remembering why the subtraction direction matters.

## Solution

```java
class Solution {
    public int finalValueAfterOperations(String[] operations) {
        int cp = 0,cn = 0;
        for(String s:operations){
            if(s.equals("X++") || s.equals("++X")){
                cp++;
            }
            else{
                cn++;
            }
        }
        return cp - cn;
    }
}
```
