---
id: 383
title: "Ransom Note"
difficulty: Easy
topic: hashing
language: Java
leetcode: https://leetcode.com/problems/ransom-note/
solved: Dec 02, 2026, 18:38
---

# 383. Ransom Note

Easy · Java · [LeetCode](https://leetcode.com/problems/ransom-note/)

**Solved:** Dec 02, 2026, 18:38 · **Runtime:** Beats 82.42%* · **Memory:** 45.72 MB

## Approach

Add the instances of chars of magazine.

Subtract the instances of chars of ransomNote; if it's < 0, false.

## Solution

```java
class Solution {
    public boolean canConstruct(String ransomNote, String magazine) {
        int[] chars = new int[26];
        // add the instances of chars of magazine
        for(char ch : magazine.toCharArray()){
            chars[ch - 'a']++;
        }
        //subtract the instances of chars of ransomNote if its < 0 false
        for(char ch : ransomNote.toCharArray()){
            chars[ch - 'a']--;
            if(chars[ch - 'a'] < 0){
                return false;
            }
        }
        return true;
    }
}
```
