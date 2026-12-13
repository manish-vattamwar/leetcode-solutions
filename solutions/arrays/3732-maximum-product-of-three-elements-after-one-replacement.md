---
id: 3732
title: "Maximum Product of Three Elements After One Replacement"
difficulty: Medium
topic: arrays
language: Java
leetcode: https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/
solved: Dec 12, 2026, 11:01
---

# 3732. Maximum Product of Three Elements After One Replacement

Medium · Java · [LeetCode](https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/)

**Solved:** Dec 12, 2026, 11:01 · **Runtime:** Beats 94.55%* · **Memory:** 96.97 MB

## Approach

Just writing long at the first variable is enough due to the type hierarchy: all the others get promoted to long before multiplication.

## Solution

```java
class Solution {
    public long maxProduct(int[] nums) {
        int max1 = 0;
        int max2 = 0;
        for(int num : nums){
            int a = Math.abs(num);
            if(a > max1){
                max2 = max1;
                max1 = a;
            }else if(a > max2){
                max2 = a;
            }
        }
        return (long) max1 * max2 * 100_000;
    }
}
```
