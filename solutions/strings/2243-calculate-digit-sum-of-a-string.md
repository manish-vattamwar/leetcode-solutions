---
id: 2243
title: "Calculate Digit Sum of a String"
difficulty: Easy
topic: strings
language: Java
leetcode: https://leetcode.com/problems/calculate-digit-sum-of-a-string/
solved: Nov 16, 2026, 10:57
---

# 2243. Calculate Digit Sum of a String

Easy · Java · [LeetCode](https://leetcode.com/problems/calculate-digit-sum-of-a-string/)

**Solved:** Nov 16, 2026, 10:57 · **Runtime:** Beats 98.69%* · **Memory:** 42.54 MB

## Approach

_No notes yet._

## Solution

```java
class Solution {
    public String digitSum(String s, int k) {
        StringBuilder sb = new StringBuilder();
        while(s.length() > k){
            int sum = 0;
            for(int i = 0;i<s.length();i++){
                sum += s.charAt(i) - '0';
                if((i+1)%k == 0 || i == s.length() - 1){
                    sb.append(String.valueOf(sum));
                    sum = 0;
                }
            }
            s = sb.toString();
            sb.setLength(0);
        }
        return s;
    }
}
```
