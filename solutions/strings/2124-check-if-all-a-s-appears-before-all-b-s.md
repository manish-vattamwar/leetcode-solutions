---
id: 2124
title: "Check if All A's Appears Before All B's"
difficulty: Easy
topic: strings
language: Java
leetcode: https://leetcode.com/problems/check-if-all-a-s-appears-before-all-b-s/
solved: Nov 22, 2026, 13:14
---

# 2124. Check if All A's Appears Before All B's

Easy · Java · [LeetCode](https://leetcode.com/problems/check-if-all-a-s-appears-before-all-b-s/)

**Solved:** Nov 22, 2026, 13:14 · **Runtime:** Beats 100.00%* · **Memory:** 42.16 MB

## Approach

_No notes yet._

## Solution

```java
class Solution {
    public boolean checkString(String s) {
        int n = s.length();
        for(int i = 1;i<n;i++){
            if(s.charAt(i) - s.charAt(i - 1) == -1){
                return false;
            }
        }
        return true;
    }
}
Approach 2 (Java)
class Solution {
    public boolean checkString(String s) {
        int flag = s.indexOf("ba");
        return flag == -1;
    }
}
Approach 3 (Java)
class Solution {
    public boolean checkString(String s) {
        return s.indexOf("ba") == -1;
    }
}
```
