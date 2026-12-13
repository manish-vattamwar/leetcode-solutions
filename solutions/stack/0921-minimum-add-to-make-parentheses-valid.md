---
id: 921
title: "Minimum Add to Make Parentheses Valid"
difficulty: Medium
topic: stack
language: Java
leetcode: https://leetcode.com/problems/minimum-add-to-make-parentheses-valid/
solved: Oct 06, 2026, 19:14
---

# 921. Minimum Add to Make Parentheses Valid

Medium · Java · [LeetCode](https://leetcode.com/problems/minimum-add-to-make-parentheses-valid/)

**Solved:** Oct 06, 2026, 19:14 · **Runtime:** Beats 100.00%* · **Memory:** 42.44 MB

## Approach

Count of closed without open and remaining opens.

Also did with stack but this was better.

## Solution

```java
class Solution {
    public int minAddToMakeValid(String s) {
        int n = s.length();
        int count = 0;
        int open = 0;
        for(int i = 0;i<n;i++){
            char c = s.charAt(i);
            if(c == '('){
                open++;
            }else{
                if(open > 0){
                    open--;
                }else{
                    count++;
                }
            }
        }
        return open+count;
    }
}
```
