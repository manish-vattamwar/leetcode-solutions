---
id: 20
title: "Valid Parentheses"
difficulty: Easy
topic: stack
language: Java
leetcode: https://leetcode.com/problems/valid-parentheses/
solved: Oct 01, 2026, 16:31
---

# 20. Valid Parentheses

Easy · Java · [LeetCode](https://leetcode.com/problems/valid-parentheses/)

**Solved:** Oct 01, 2026, 16:31 · **Runtime:** Beats 85.93%* · **Memory:** 43.46 MB

## Approach

(No notes written yet — add your own thoughts on this one.)

## Solution

```java
class Solution {
    public boolean isValid(String s) {
        Stack<Character> stack = new Stack<>();
        String opening = "({[";
            String closing = ")}]";
        for(char c:s.toCharArray()){
            if(opening.indexOf(c) != -1){
                stack.push(c);
            }else{
                if(stack.isEmpty()){
                    return false;
                }else{
                    if(c == ')' && stack.peek() == '('){
                        stack.pop();
                    }else if(c == '}' && stack.peek() == '{'){
                        stack.pop();
                    }else if(c == ']' && stack.peek() == '['){
                        stack.pop();
                    }else{
                        return false;
                    }
                }
            }
        }
        return stack.isEmpty();
    }
}
```
