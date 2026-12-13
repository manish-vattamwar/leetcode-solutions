---
id: 680
title: "Valid Palindrome II"
difficulty: Easy
topic: two-pointers
language: Java
leetcode: https://leetcode.com/problems/valid-palindrome-ii/
solved: Oct 29, 2026, 19:52
---

# 680. Valid Palindrome II

Easy · Java · [LeetCode](https://leetcode.com/problems/valid-palindrome-ii/)

**Solved:** Oct 29, 2026, 19:52 · **Runtime:** Beats 18.34%* · **Memory:** 46.86 MB

## Approach

(No notes written yet — add your own thoughts on this one.)

## Solution

```java
class Solution {
    public boolean validPalindrome(String s) {
        int n = s.length();
        int l = 0;
        int r = n - 1;
        while(l < r){
            if(s.charAt(l) != s.charAt(r)){
                String a = s.substring(l+1,r+1);
                String b = s.substring(l,r);
                if(isPal(a) || isPal(b)){
                    return true;
                }else{
                    return false;
                }
            }
            l++;
            r--;
        }
        return true;
    }
    public static boolean isPal(String s){
        int l = 0;
        int r = s.length() - 1;
        while(l<=r){
            if(s.charAt(l) != s.charAt(r)){
                return false;
            }
            l++;
            r--;
        }
        return true;
    }
}
```
