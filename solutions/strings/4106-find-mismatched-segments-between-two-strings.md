---
id: 4106
title: "Find Mismatched Segments Between Two Strings"
difficulty: Medium
topic: strings
language: Java
leetcode: https://leetcode.com/problems/find-mismatched-segments-between-two-strings/
solved: Nov 21, 2026, 17:06
---

# 4106. Find Mismatched Segments Between Two Strings

Medium · Java · [LeetCode](https://leetcode.com/problems/find-mismatched-segments-between-two-strings/)

**Solved:** Nov 21, 2026, 17:06 · **Runtime:** Beats 43.62%* · **Memory:** 46.39 MB

## Approach

Do using substring next time.

## Solution

```java
class Solution {
    public List<List<String>> findMismatchedSegments(String s1, String s2) {
        List<List<String>> list = new ArrayList<>();
        int n = s1.length();
        StringBuilder sb1 = new StringBuilder();
        StringBuilder sb2 = new StringBuilder();
        int idx = 0;
        for(int i = 0;i<n;i++){
            char ch1 = s1.charAt(i);
            char ch2 = s2.charAt(i);
            if(ch1 != ch2){
                sb1.append(ch1);
                sb2.append(ch2);
            }else{
                if(sb1.length() > 0){
                    list.add(new ArrayList<>());
                    list.get(idx).add(sb1.toString());
                    list.get(idx).add(sb2.toString());
                    sb1.setLength(0);
                    sb2.setLength(0);
                    idx++;
                }
            }
        }
        if(sb1.length() > 0){
            list.add(new ArrayList<>());
            list.get(idx).add(sb1.toString());
            list.get(idx).add(sb2.toString());
        }
        return list;
        //do using substring next time.
    }
}
```
