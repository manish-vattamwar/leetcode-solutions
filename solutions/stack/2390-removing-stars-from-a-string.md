---
id: 2390
title: "Removing Stars From a String"
difficulty: Medium
topic: stack
language: Java
leetcode: https://leetcode.com/problems/removing-stars-from-a-string/
solved: Oct 05, 2026, 23:20
---

# 2390. Removing Stars From a String

Medium · Java · [LeetCode](https://leetcode.com/problems/removing-stars-from-a-string/)

**Solved:** Oct 05, 2026, 23:20 · **Runtime:** Beats 83.27%* · **Memory:** 47.68 MB

## Approach

Used push and pop ops before but time complexity showed being more i dont know why.

## Solution

```java
class Solution {
    public String removeStars(String s) {
        StringBuilder stack = new StringBuilder();
        for (char c : s.toCharArray()) {
            if (c == '*') {
                stack.deleteCharAt(stack.length() - 1);
            } else {
                stack.append(c);
            }
        }
        return stack.toString();
    }
}
```
