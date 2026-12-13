---
id: 1324
title: "Print Words Vertically"
difficulty: Medium
topic: strings
language: Java
leetcode: https://leetcode.com/problems/print-words-vertically/
solved: Nov 19, 2026, 12:27
---

# 1324. Print Words Vertically

Medium · Java · [LeetCode](https://leetcode.com/problems/print-words-vertically/)

**Solved:** Nov 19, 2026, 12:27 · **Runtime:** Beats 100.00%* · **Memory:** 42.64 MB

## Approach

Split the sentence into words, then read the letters of each word vertically and collect them into a list.

The number of rows in the result equals the length of the longest word (max), so that is the upper bound for the loop.

For each index up to max: if the index exists in a word, append its character, otherwise append a space. Then strip the trailing spaces (stripTrailing) and add the row to the result.

Time: O(N + K*M) — N for the split and K*M for the loop. Space: O(N + K*M). (N = length of s, K = number of words, M = longest word length.)

## Solution

```java
class Solution {
    public List<String> printVertically(String s) {
        List<String> list = new ArrayList<>();
        String[] words = s.split(" ");
        int max = 0;
        for(String word:words){
            max = Math.max(max,word.length());
        }
        for(int i = 0;i<max;i++){
            StringBuilder sb = new StringBuilder();
            for(String word:words){
                if(i < word.length()){
                    sb.append(word.charAt(i));
                }else{
                    sb.append(" ");
                }
            }
            String temp = sb.toString();
            temp = temp.stripTrailing();
            list.add(temp);
        }
        return list;
    }
}
```
