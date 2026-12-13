---
id: 3360
title: "Stone Removal Game"
difficulty: Easy
topic: math
language: Java
leetcode: https://leetcode.com/problems/stone-removal-game/
solved: Nov 26, 2026, 16:31
---

# 3360. Stone Removal Game

Easy · Java · [LeetCode](https://leetcode.com/problems/stone-removal-game/)

**Solved:** Nov 26, 2026, 16:31 · **Runtime:** Beats 100.00%* · **Memory:** 41.62 MB

## Approach

_No notes yet._

## Solution

```java
class Solution {
    public boolean canAliceWin(int n) {
        int count = 0;
        int stones = 10;
        if(n < 10){
            return false;
        }
        while(n >= stones){
            n -= stones;
            stones--;
            count++;
        }
        return count % 2 != 0;
    }
}
```
