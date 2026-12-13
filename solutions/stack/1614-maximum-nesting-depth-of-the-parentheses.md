---
id: 1614
title: "Maximum Nesting Depth of the Parentheses"
difficulty: Easy
topic: stack
language: Java
leetcode: https://leetcode.com/problems/maximum-nesting-depth-of-the-parentheses/
solved: Sep 28, 2026, 18:17
---

# 1614. Maximum Nesting Depth of the Parentheses

Easy · Java · [LeetCode](https://leetcode.com/problems/maximum-nesting-depth-of-the-parentheses/)

**Solved:** Sep 28, 2026, 18:17 · **Runtime:** Beats 100.00%* · **Memory:** 43.00 MB

## Approach

First version used a Stack<Character>: push on '(' and update max with stack.size(), pop on ')'. Left it commented out in the code.

Swapped the stack for a plain counter (count++ on '(', count-- on ')') and track the max of count as I go.

## Solution

```java
class Solution {
    public int maxDepth(String s) {
        // Stack<Character> stack = new Stack<>();
        int max = 0;
        // for(char c:s.toCharArray()){
            //     if(c == '('){
                //         stack.push(c);
                //         max = Math.max(max,stack.size());
                //     }else if(c == ')'){
                //         stack.pop();
                //     }
            // }
        int count = 0;
        for(char c:s.toCharArray()){
            if(c == '('){
                count++;
                max = Math.max(count,max);
            }
            if(c == ')'){
                count--;
            }
        }
        return max;
    }
}
```
