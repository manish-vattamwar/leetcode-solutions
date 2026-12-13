---
id: 1021
title: "Remove Outermost Parentheses"
difficulty: Easy
topic: stack
language: Java
leetcode: https://leetcode.com/problems/remove-outermost-parentheses/
solved: Oct 08, 2026, 17:39
---

# 1021. Remove Outermost Parentheses

Easy · Java · [LeetCode](https://leetcode.com/problems/remove-outermost-parentheses/)

**Solved:** Oct 08, 2026, 17:39 · **Runtime:** Beats 99.76%* · **Memory:** 43.58 MB

## Approach

Alternate version I also tried: on ')' check count != 1 before decrementing, instead of decrementing first and then checking count != 0.

## Solution

```java
class Solution {
    public String removeOuterParentheses(String s) {
        StringBuilder sb = new StringBuilder();
        int count = 0;
        for(char c : s.toCharArray()){
            if(c == '('){
                if(count != 0){
                    sb.append(c);
                }
                count++;
            }else{
                count--;
                if(count != 0){
                    sb.append(c);
                }
            }
        }
        return sb.toString();
    }
}
```
