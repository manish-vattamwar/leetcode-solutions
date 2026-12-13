---
id: 1002
title: "Find Common Characters"
difficulty: Easy
topic: hashing
language: Java
leetcode: https://leetcode.com/problems/find-common-characters/
solved: Oct 27, 2026, 22:56
---

# 1002. Find Common Characters

Easy · Java · [LeetCode](https://leetcode.com/problems/find-common-characters/)

**Solved:** Oct 27, 2026, 22:56 · **Runtime:** Beats 45.86%* · **Memory:** 44.54 MB

## Approach

(No notes written yet — add your own thoughts on this one.)

## Solution

```java
class Solution {
    public List<String> commonChars(String[] words) {
        int n = words.length;
        int[][] fre = new int[n][26];
        List<String> list = new ArrayList<>();
        for(int i = 0;i<n;i++){
            for(char c : words[i].toCharArray()){
                fre[i][c - 'a']++;
            }
        }
        for(int j = 0;j<26;j++){
            boolean flag = true;
            int val = fre[0][j];
            for(int i = 1;i<n;i++){
                if(val > 0 && fre[i][j] == 0){
                    flag = false;
                    break;
                }
                val = Math.min(val,fre[i][j]);
            }
            if(flag){
                for(int i = 0;i<val;i++){
                    list.add(String.valueOf((char)('a'+j)));
                }
            }
        }
        return list;
    }
}
```
