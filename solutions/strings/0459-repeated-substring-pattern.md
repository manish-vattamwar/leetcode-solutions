---
id: 459
title: "Repeated Substring Pattern"
difficulty: Easy
topic: strings
language: Java
leetcode: https://leetcode.com/problems/repeated-substring-pattern/
solved: Dec 04, 2026, 13:32
---

# 459. Repeated Substring Pattern

Easy · Java · [LeetCode](https://leetcode.com/problems/repeated-substring-pattern/)

**Solved:** Dec 04, 2026, 13:32 · **Runtime:** Beats 55.03%* · **Memory:** 46.08 MB

## Approach

_No notes yet._

## Solution

```java
class Solution {
    public boolean repeatedSubstringPattern(String s) {
        String str = s+s;
        String str1 = str.substring(1,str.length()-1);
        return str1.contains(s);
    }
}
```
