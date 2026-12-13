---
id: 151
title: "Reverse Words in a String"
difficulty: Medium
topic: strings
language: Java
leetcode: https://leetcode.com/problems/reverse-words-in-a-string/
solved: Nov 27, 2026, 12:04
---

# 151. Reverse Words in a String

Medium · Java · [LeetCode](https://leetcode.com/problems/reverse-words-in-a-string/)

**Solved:** Nov 27, 2026, 12:04 · **Runtime:** Beats 72.21%* · **Memory:** 43.69 MB

## Approach

_No notes yet._

## Solution

```java
class Solution {
    public String reverseWords(String s) {
        String[] words = s.trim().split("\\s+");
        StringBuilder sb = new StringBuilder();
        int n = words.length;
        for(int i = n - 1;i>= 0;i--){
            sb.append(words[i]);
            if(i != 0){
                sb.append(" ");
            }
        }
        return sb.toString();
    }
}
```
