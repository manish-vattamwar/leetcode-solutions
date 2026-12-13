---
id: 3536
title: "Maximum Product of Two Digits"
difficulty: Easy
topic: math
language: Java
leetcode: https://leetcode.com/problems/maximum-product-of-two-digits/
solved: Nov 17, 2026, 17:55
---

# 3536. Maximum Product of Two Digits

Easy · Java · [LeetCode](https://leetcode.com/problems/maximum-product-of-two-digits/)

**Solved:** Nov 17, 2026, 17:55 · **Runtime:** Beats 56.26%* · **Memory:** 42.28 MB

## Approach

Find the 2 maximum digits.

## Solution

```java
class Solution {
    public int maxProduct(int n) {
        // find the 2 maximum digits
        int max1 = 0;
        int max2 = 0;
        while(n > 0){
            int rem = n % 10;
            if(rem > max1){
                max2 = max1;
                max1 = rem;
            }
            else if(rem > max2){
                max2 = rem;
            }
            n /= 10;
        }
        return max1 * max2;
    }
}
```
