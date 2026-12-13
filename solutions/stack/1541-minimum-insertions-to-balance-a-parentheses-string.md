---
id: 1541
title: "Minimum Insertions to Balance a Parentheses String"
difficulty: Medium
topic: stack
language: Java
leetcode: https://leetcode.com/problems/minimum-insertions-to-balance-a-parentheses-string/
solved: Oct 09, 2026
---

# 1541. Minimum Insertions to Balance a Parentheses String

Medium · Java · [LeetCode](https://leetcode.com/problems/minimum-insertions-to-balance-a-parentheses-string/)

**Solved:** Oct 09, 2026 · **Runtime:** Beats ~80%* · **Memory:** —

## Approach

Goal is to balance the string with the fewest insertions. Every '(' needs two consecutive '))' to close it.

Approach 1 (stack): push every '('. On a ')', if the next char is also ')', the pair closes one '(' so consume both. If it's a lone ')', it needs one extra ')' inserted (count++). With no unmatched '(' on the stack, a '))' pair needs one '(' inserted, and a lone ')' needs both a '(' and a ')' (count += 2).

At the end, every '(' still left over needs two ')' — that's stack.size() * 2.

Approach 2 (no stack): the stack was only answering one question — how many unmatched '(' do I have right now? So a plain counter (open) does the same job and brings space down to O(1).

## Solution

```java
// Approach 1: Stack
class Solution {
    public int minInsertions(String s) {
        Stack<Character> stack = new Stack<>();
        int count = 0;
        int n = s.length();
        for (int i = 0; i < n; i++) {
            char c = s.charAt(i);
            if (c == '(') {
                stack.push('(');
            } else {
                if (!stack.isEmpty()) {
                    if (i < n - 1 && s.charAt(i + 1) == ')') {
                        stack.pop();
                        i++;
                    } else {
                        stack.pop();
                        count++;
                    }
                } else {
                    if (i < n - 1 && s.charAt(i + 1) == ')') {
                        count++;
                        i++;
                    } else {
                        count += 2;
                    }
                }
            }
        }
        count += stack.size() * 2;
        return count;
    }
}
// Approach 2: Optimized — no stack, just a counter
class Solution {
    public int minInsertions(String s) {
        int open = 0;
        int count = 0;
        int n = s.length();
        for (int i = 0; i < n; i++) {
            char c = s.charAt(i);
            if (c == '(') {
                open++;
            } else {
                if (open > 0) {
                    if (i < n - 1 && s.charAt(i + 1) == ')') {
                        open--;
                        i++;
                    } else {
                        open--;
                        count++;
                    }
                } else {
                    if (i < n - 1 && s.charAt(i + 1) == ')') {
                        count++;
                        i++;
                    } else {
                        count += 2;
                    }
                }
            }
        }
        count += open * 2;
        return count;
    }
}
```
