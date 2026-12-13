---
id: 3223
title: "Minimum Number of Changes to Make Binary String Beautiful"
difficulty: Medium
topic: strings
language: Java
leetcode: https://leetcode.com/problems/minimum-number-of-changes-to-make-binary-string-beautiful/
solved: Nov 18, 2026, 14:07
---

# 3223. Minimum Number of Changes to Make Binary String Beautiful

Medium · Java · [LeetCode](https://leetcode.com/problems/minimum-number-of-changes-to-make-binary-string-beautiful/)

**Solved:** Nov 18, 2026, 14:07 · **Runtime:** Beats 97.56%* · **Memory:** 45.80 MB

## Approach

For a binary string of even length to be beautiful, all the even-length substrings that can be partitioned must be beautiful. So if the partitioned substrings of length 4 are beautiful, the substrings of length 8 are too. With that logic, all we need to check is that the substrings of length 2 are beautiful.

So we partition the whole string and check whether every substring of length 2 is beautiful.

Iterate from 1 to n-1 in steps of 2 and count the instances where s[i] != s[i-1].

## Solution

```java
class Solution {
    public int minChanges(String s) {
        int n = s.length();
        int count = 0;
        for(int i = 1;i<n;i = i+2){
            if(s.charAt(i) != s.charAt(i-1)){//xor would also work here.
                count++;
            }
        }
        return count;
    }
}
```
