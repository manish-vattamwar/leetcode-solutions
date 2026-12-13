---
id: 1266
title: "Minimum Time Visiting All Points"
difficulty: Easy
topic: math
language: Java
leetcode: https://leetcode.com/problems/minimum-time-visiting-all-points/
solved: Sep 27, 2026, 16:51
---

# 1266. Minimum Time Visiting All Points

Easy · Java · [LeetCode](https://leetcode.com/problems/minimum-time-visiting-all-points/)

**Solved:** Sep 27, 2026, 16:51 · **Runtime:** Beats 97.79%* · **Memory:** 44.84 MB

## Approach

Key insight: time between two points is max(|x-diff|, |y-diff|) — because diagonal moves cover one unit of x AND one unit of y in a single second, so you 'get the shorter axis for free' while covering the longer one.

Just sum this max() across every consecutive pair of points.

## Solution

```java
class Solution {
    public int minTimeToVisitAllPoints(int[][] points) {
        int time = 0;
        for(int i = 1;i<points.length;i++){
            time += Math.max(
            Math.abs(points[i][0] - points[i-1][0]),
            Math.abs(points[i][1] - points[i-1][1])
            );
        }
        return time;
    }
}
```
