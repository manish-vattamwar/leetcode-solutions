---
id: 1491
title: "Average Salary Excluding the Minimum and Maximum Salary"
difficulty: Easy
topic: arrays
language: Java
leetcode: https://leetcode.com/problems/average-salary-excluding-the-minimum-and-maximum-salary/
solved: Nov 29, 2026, 17:27
---

# 1491. Average Salary Excluding the Minimum and Maximum Salary

Easy · Java · [LeetCode](https://leetcode.com/problems/average-salary-excluding-the-minimum-and-maximum-salary/)

**Solved:** Nov 29, 2026, 17:27 · **Runtime:** Beats 100.00%* · **Memory:** 44.98 MB

## Approach

Type cast sum before performing the operation.

## Solution

```java
class Solution {
    public double average(int[] salary) {
        int sum = 0;
        int min = Integer.MAX_VALUE;
        int max = 999;
        int n = salary.length - 2;
        for(int i : salary){
            sum += i;
            max = Math.max(max,i);
            min = Math.min(min,i);
        }
        // type cast sum before performing the operation.
        sum -= max + min;
        return (double) sum / n;
    }
}
```
