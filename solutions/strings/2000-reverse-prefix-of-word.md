---
id: 2000
title: "Reverse Prefix of Word"
difficulty: Easy
topic: strings
language: Java
leetcode: https://leetcode.com/problems/reverse-prefix-of-word/
solved: Oct 02, 2026, 15:40
---

# 2000. Reverse Prefix of Word

Easy · Java · [LeetCode](https://leetcode.com/problems/reverse-prefix-of-word/)

**Solved:** Oct 02, 2026, 15:40 · **Runtime:** Beats 100.00%* · **Memory:** 42.84 MB

## Approach

(No notes written yet — add your own thoughts on this one.)

## Solution

```java
class Solution {
    public String reversePrefix(String word, char ch) {
        int idx = word.indexOf(ch);
        if(idx == -1)
        return word;
        StringBuilder sb = new StringBuilder();
        for(int i = idx;i>=0;i--){
            sb.append(word.charAt(i));
        }
        sb.append(word.substring(idx+1));
        return sb.toString();
    }
}
```
