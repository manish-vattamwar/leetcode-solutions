---
id: 2778
title: "Sum of Squares of Special Elements"
difficulty: Easy
topic: arrays
language: Java
leetcode: https://leetcode.com/problems/sum-of-squares-of-special-elements/
solved: Oct 11, 2026, 13:41
---

# 2778. Sum of Squares of Special Elements

Easy · Java · [LeetCode](https://leetcode.com/problems/sum-of-squares-of-special-elements/)

**Solved:** Oct 11, 2026, 13:41 · **Runtime:** Beats 100.00%* · **Memory:** 46.28 MB

## Approach

(No notes written yet — add your own thoughts on this one.)

## Solution

```java
class Solution {
    public int sumOfSquares(int[] nums) {
        int sum = 0;
        int n = nums.length;
        for(int i = 1;i<=n;i++){
            if(n % i == 0){
                sum += nums[i-1] * nums[i-1];
            }
        }
        return sum;
    }
}
```
