---
id: 258
title: "Add Digits"
difficulty: Easy
topic: math
language: Java
leetcode: https://leetcode.com/problems/add-digits/
solved: Nov 16, 2026, 11:22
---

# 258. Add Digits

Easy · Java · [LeetCode](https://leetcode.com/problems/add-digits/)

**Solved:** Nov 16, 2026, 11:22 · **Runtime:** Beats 99.05%* · **Memory:** 41.93 MB

## Approach

For base 10 numbers, it's equivalent to the remainder obtained from dividing by 9, and the result is called the digital root.

## Solution

```java
class Solution {
    public int addDigits(int num) {
        //for base 10 numbers its equivalent to remainder obtained from dividing by 9 and the result is called digital root
        return (num % 9 == 0 && num != 0) ? 9 : num%9;
    }
}
```
