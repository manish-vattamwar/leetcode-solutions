---
id: 2119
title: "A Number After a Double Reversal"
difficulty: Easy
topic: math
language: Java
leetcode: https://leetcode.com/problems/a-number-after-a-double-reversal/
solved: Nov 27, 2026, 11:52
---

# 2119. A Number After a Double Reversal

Easy · Java · [LeetCode](https://leetcode.com/problems/a-number-after-a-double-reversal/)

**Solved:** Nov 27, 2026, 11:52 · **Runtime:** Beats 100.00%* · **Memory:** 41.65 MB

## Approach

_No notes yet._

## Solution

```java
class Solution {
    public boolean isSameAfterReversals(int num) {
        return num % 10 != 0 || num == 0;
    }
}
```
