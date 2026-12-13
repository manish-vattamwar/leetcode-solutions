---
id: 2351
title: "First Letter to Appear Twice"
difficulty: Easy
topic: hashing
language: Java
leetcode: https://leetcode.com/problems/first-letter-to-appear-twice/
solved: Dec 11, 2026, 15:28
---

# 2351. First Letter to Appear Twice

Easy · Java · [LeetCode](https://leetcode.com/problems/first-letter-to-appear-twice/)

**Solved:** Dec 11, 2026, 15:28 · **Runtime:** Beats 100.00%* · **Memory:** 42.41 MB

## Approach

(No notes written yet — add your own thoughts on this one.)

## Solution — Approach 1

```java
class Solution {
    public char repeatedCharacter(String s) {
        int[][] chars = new int[26][2];
        int n = s.length();
        for(int i = 0;i<n;i++){
            char ch = s.charAt(i);
            chars[ch-'a'][0]++;
            if(chars[ch-'a'][0] == 2){
                chars[ch - 'a'][1] = i;
            }
        }
        int min = n;
        char first = 'a';
        for(int i = 0;i<26;i++){
            if(chars[i][0] > 1){
                if(chars[i][1] < min){
                    min = chars[i][1];
                    first = (char)('a' + i);
                }
            }
        }
        return first;
    }
}
```

## Solution — Approach 2

```java
class Solution {
    public char repeatedCharacter(String s) {
        HashSet<Character> set = new HashSet<>();
        for(char ch : s.toCharArray()){
            if(set.contains(ch)){
                return ch;
            }
            set.add(ch);
        }
        return 'a';
    }
}
```
