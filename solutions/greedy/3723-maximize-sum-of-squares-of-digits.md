---
id: 3723
title: "Maximize Sum of Squares of Digits"
difficulty: Medium
topic: greedy
language: Java
leetcode: https://leetcode.com/problems/maximize-sum-of-squares-of-digits/
solved: Oct 14, 2026, 15:40
---

# 3723. Maximize Sum of Squares of Digits

Medium · Java · [LeetCode](https://leetcode.com/problems/maximize-sum-of-squares-of-digits/)

**Solved:** Oct 14, 2026, 15:40 · **Runtime:** Beats 19.32%* · **Memory:** 47.86 MB

## Approach

_No notes yet._

## Solution

```java
class Solution {
    public String maxSumOfSquares(int num, int sum) {
        StringBuilder ans = new StringBuilder();
        if(sum > 9 * num){
            return "";
        }
        while(num > 0){
            if(sum < 9){
                ans.append(sum);
                sum = 0;
            }else{
                ans.append(9);
                sum -= 9;
            }
            num--;
        }
        return ans.toString();
    }
}
```
