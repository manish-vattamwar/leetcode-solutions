---
id: 387
title: "First Unique Character in a String"
difficulty: Easy
topic: hashing
language: Java
leetcode: https://leetcode.com/problems/first-unique-character-in-a-string/
solved: Dec 11, 2026, 15:14
---

# 387. First Unique Character in a String

Easy · Java · [LeetCode](https://leetcode.com/problems/first-unique-character-in-a-string/)

**Solved:** Dec 11, 2026, 15:14 · **Runtime:** Beats 94.18%* · **Memory:** 45.94 MB

## Approach

(No notes written yet — add your own thoughts on this one.)

## Solution

```java
class Solution {
    public int firstUniqChar(String s) {
        int[] fre = new int[26];
        for(char ch : s.toCharArray()){
            fre[ch - 'a']++;
        }
        for(int i = 0;i<s.length();i++){
            if(fre[s.charAt(i) - 'a'] == 1){
                return i;
            }
        }
        return -1;
    }
}
```
