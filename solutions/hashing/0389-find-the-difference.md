---
id: 389
title: "Find the Difference"
difficulty: Easy
topic: hashing
language: Java
leetcode: https://leetcode.com/problems/find-the-difference/
solved: Nov 15, 2026, 19:42
---

# 389. Find the Difference

Easy · Java · [LeetCode](https://leetcode.com/problems/find-the-difference/)

**Solved:** Nov 15, 2026, 19:42 · **Runtime:** Beats 99.79%* · **Memory:** 42.23 MB

## Approach

Approach 1: two HashMaps of character counts, compare them

Approach 2: sort both strings, first mismatch is the answer (else last char of t)

Approach 3: one count array, the letter with an odd count is the extra one

Approach 4 (submitted): XOR every char of s and t, pairs cancel

## Solution

```java
// Approach 1: two HashMaps (character counts)
class Solution {
    public char findTheDifference(String s, String t) {
        if(s.isEmpty()){
            return t.charAt(0);
        }
        HashMap<Character,Integer> map1 = new HashMap<>();
        HashMap<Character,Integer> map2 = new HashMap<>();
        int n = s.length();
        for(int i = 0;i<n+1;i++){
            map2.put(t.charAt(i),map2.getOrDefault(t.charAt(i),0)+1);
            if(i < n){
                map1.put(s.charAt(i),map1.getOrDefault(s.charAt(i),0)+1);
            }
        }
        char ans = 'a';
        for(char c : map2.keySet()){
            if(!map1.containsKey(c)){
                ans = c;
                break;
            }else{
                if(map2.get(c) != map1.get(c)){
                    ans = c;
                    break;
                }
            }
        }
        return ans;
    }
}
// Approach 2: sort both, first mismatch
class Solution {
    public char findTheDifference(String s, String t) {
        char[] arr1 = s.toCharArray();
        char[] arr2 = t.toCharArray();
        Arrays.sort(arr1);
        Arrays.sort(arr2);
        int n = arr1.length;
        for(int i = 0;i<n;i++){
            if(arr1[i] != arr2[i]){
                return arr2[i];
            }
        }
        return arr2[n];
    }
}
// Approach 3: single frequency array, odd count = extra letter
class Solution {
    public char findTheDifference(String s, String t) {
        int[] fre = new int[26];
        for(int i = 0;i<s.length();i++){
            char c1 = s.charAt(i);
            char c2 = t.charAt(i);
            fre[c1 - 'a']++;
            fre[c2 - 'a']++;
        }
        fre[t.charAt(s.length()) - 'a']++;
        char ans = 'a';
        for(int i = 0;i<26;i++){
            if(fre[i] % 2 != 0){
                ans = (char)('a' + i);
                break;
            }
        }
        return ans;
    }
}
// Approach 4 (submitted): XOR everything, pairs cancel out
class Solution {
    public char findTheDifference(String s, String t) {
        int ans = 0;
        for(char c:s.toCharArray()){
            ans ^= c;
        }
        for(char c:t.toCharArray()){
            ans ^= c;
        }
        return (char)ans;
    }
}
```
