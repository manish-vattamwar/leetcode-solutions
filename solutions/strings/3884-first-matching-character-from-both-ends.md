---
id: 3884
title: "First Matching Character From Both Ends"
difficulty: Easy
topic: strings
language: Java
leetcode: https://leetcode.com/problems/first-matching-character-from-both-ends/
solved: Dec 04, 2026, 10:31
---

# 3884. First Matching Character From Both Ends

Easy · Java · [LeetCode](https://leetcode.com/problems/first-matching-character-from-both-ends/)

**Solved:** Dec 04, 2026, 10:31 · **Runtime:** Beats 81.30%* · **Memory:** 43.30 MB

## Approach

_No notes yet._

## Solution

```java
class Solution {
    public int firstMatchingIndex(String s) {
        int n = s.length();
        for(int i = 0;i<n;i++){
            if(s.charAt(i) == s.charAt(n - i - 1)){
                return i;
            }
        }
        return -1;
    }
}
```
