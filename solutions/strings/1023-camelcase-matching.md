---
id: 1023
title: "Camelcase Matching"
difficulty: Medium
topic: strings
language: Java
leetcode: https://leetcode.com/problems/camelcase-matching/
solved: Nov 29, 2026, 17:12
---

# 1023. Camelcase Matching

Medium · Java · [LeetCode](https://leetcode.com/problems/camelcase-matching/)

**Solved:** Nov 29, 2026, 17:12 · **Runtime:** Beats 100.00%* · **Memory:** 42.21 MB

## Approach

_No notes yet._

## Solution

```java
class Solution {
    public List<Boolean> camelMatch(String[] queries, String pattern) {
        List<Boolean> res = new ArrayList<>();
        int m = pattern.length();
        for(String word : queries){
            int n = word.length();
            int j = 0;
            boolean flag = true;
            for(int i = 0;i<n;i++){
                if(j < m && pattern.charAt(j) == word.charAt(i)){
                    j++;
                }else if (Character.isUpperCase(word.charAt(i))){
                    flag = false;
                    break;
                }
            }
            res.add(flag && j == m);
        }
        return res;
    }
}
```
