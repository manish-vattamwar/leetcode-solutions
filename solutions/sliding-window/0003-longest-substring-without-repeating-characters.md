---
id: 3
title: "Longest Substring Without Repeating Characters"
difficulty: Medium
topic: sliding-window
language: Java
leetcode: https://leetcode.com/problems/longest-substring-without-repeating-characters/
solved: Nov 13, 2026, 17:38
---

# 3. Longest Substring Without Repeating Characters

Medium · Java · [LeetCode](https://leetcode.com/problems/longest-substring-without-repeating-characters/)

**Solved:** Nov 13, 2026, 17:38 · **Runtime:** Beats 46.52%* · **Memory:** 47.56 MB

## Approach

_No notes yet._

## Solution

```java
class Solution {
    public int lengthOfLongestSubstring(String s) {
        int n=s.length();
        int l=0;
        int max=0;
        HashSet<Character> se=new HashSet<>();
        for(int r=0;r<n;r++){
            while(se.contains(s.charAt(r))){
                se.remove(s.charAt(l));
                l++;
            }
            se.add(s.charAt(r));
            max=Math.max(max,r-l+1);
        }
        return max;
    }
}
```
