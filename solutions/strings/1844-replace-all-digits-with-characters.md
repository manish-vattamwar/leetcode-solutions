---
id: 1844
title: "Replace All Digits with Characters"
difficulty: Easy
topic: strings
language: Java
leetcode: https://leetcode.com/problems/replace-all-digits-with-characters/
solved: Dec 13, 2026, 11:22
---

# 1844. Replace All Digits with Characters

Easy · Java · [LeetCode](https://leetcode.com/problems/replace-all-digits-with-characters/)

**Solved:** Dec 13, 2026, 11:22 · **Runtime:** Beats 100.00%* · **Memory:** 42.25 MB

## Approach

'1' → Character value 49

'1' - '0' → Integer 1

Integer.parseInt("1") → Integer 1

## Solution

```java
class Solution {
    public String replaceDigits(String s) {
        char[] arr = s.toCharArray();
        int n = s.length();
        for(int i = 1;i<n;i+=2){
            arr[i] = (char) (arr[i-1] + arr[i] - '0');
        }
        return String.valueOf(arr);
    }
}
Approach 1 (Java)
class Solution {
    public String replaceDigits(String s) {
        StringBuilder sb = new StringBuilder();
        int n = s.length();
        for(int i = 0;i<n;i++){
            char ch = s.charAt(i);
            if(Character.isAlphabetic(ch)){
                sb.append(ch);
            }else{
                sb.append((char)(s.charAt(i-1) + Integer.parseInt("" + ch)));
            }
        }
        return sb.toString();
    }
}
```
