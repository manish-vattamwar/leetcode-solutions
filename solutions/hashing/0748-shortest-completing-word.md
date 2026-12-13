---
id: 748
title: "Shortest Completing Word"
difficulty: Easy
topic: hashing
language: Java
leetcode: https://leetcode.com/problems/shortest-completing-word/
solved: Oct 26, 2026
---

# 748. Shortest Completing Word

Easy · Java · [LeetCode](https://leetcode.com/problems/shortest-completing-word/)

**Solved:** Oct 26, 2026 · **Runtime:** — · **Memory:** —

## Approach

This is the third approach.

## Solution 1 — •   Runtime: —   •   Memory:

```java
class Solution {
    public String shortestCompletingWord(String licensePlate, String[] words) {
        Map<Character,Integer> letters = new HashMap<>();
        for(char c : licensePlate.toCharArray()){
            if(Character.isAlphabetic(c) && !Character.isWhitespace(c)){
                char ch = Character.toLowerCase(c);
                letters.put(ch,letters.getOrDefault(ch,0)+1);
            }
        }
        System.out.println(letters);
        String ans = "";
        for(String word:words){
            Map<Character,Integer> map = new HashMap<>();
            for(char c:word.toCharArray()){
                map.put(c,map.getOrDefault(c,0)+1);
            }
            System.out.println(map);
            boolean flag = true;
            for(char c : letters.keySet()){
                int val = letters.get(c);
                if(!map.containsKey(c)){
                    flag = false;
                    break;
                }else{
                    if(val > map.get(c)){
                        flag = false;
                        break;
                    }
                }
            }
            if(flag){
                if(ans == ""){
                    ans = word;
                }
                else if(word.length() < ans.length()){
                    ans = word;
                }
            }
        }
        return ans;
    }
}
```

## Solution 2 — •   Runtime: —   •   Memory:

```java
class Solution {
    public String shortestCompletingWord(String licensePlate, String[] words) {
        int[] license = new int[26];
        for(char c : licensePlate.toCharArray()){
            if(Character.isAlphabetic(c) && !Character.isWhitespace(c)){
                license[Character.toLowerCase(c) - 'a']++;
            }
        }
        String ans = "";
        for(String word:words){
            int[] chars = new int[26];
            for(char c:word.toCharArray()){
                chars[c - 'a']++;
            }
            boolean flag = true;
            for(int i = 0;i<26;i++){
                if(license[i] > chars[i]){
                    flag = false;
                    break;
                }
            }
            if(flag && (ans.isEmpty() || word.length() < ans.length())){
                ans = word;
            }
        }
        return ans;
    }
}
```

## Solution 3 — •   Runtime: Beats 79.75%*   •   Memory: 45.75 MB

```java
class Solution {
    public String shortestCompletingWord(String licensePlate, String[] words) {
        int[] license = new int[26];
        for(char c : licensePlate.toCharArray()){
            if(Character.isAlphabetic(c) && !Character.isWhitespace(c)){
                license[Character.toLowerCase(c) - 'a']++;
            }
        }
        String ans = "";
        for(String word:words){
            if(!ans.isEmpty() && word.length() >= ans.length()){
                continue;
            }
            int[] chars = new int[26];
            for(char c:word.toCharArray()){
                chars[c - 'a']++;
            }
            boolean flag = true;
            for(int i = 0;i<26;i++){
                if(license[i] > chars[i]){
                    flag = false;
                    break;
                }
            }
            if(flag){
                ans = word;
            }
        }
        return ans;
    }
}
```
