---
id: 2409
title: "Count Days Spent Together"
difficulty: Easy
topic: math
language: Java
leetcode: https://leetcode.com/problems/count-days-spent-together/
solved: Oct 25, 2026, 15:16
---

# 2409. Count Days Spent Together

Easy · Java · [LeetCode](https://leetcode.com/problems/count-days-spent-together/)

**Solved:** Oct 25, 2026, 15:16 · **Runtime:** Beats 26.92%* · **Memory:** 42.42 MB

## Approach

This was the earlier approach.

Find the max of when the overlap starts and the min of where it ends.

If there was no overlap, the difference would be negative, so return 0.

## Solution 1

```java
class Solution {
    public int countDaysTogether(String arriveAlice, String leaveAlice, String arriveBob, String leaveBob) {
        int[] days = {31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};
        int days_spent = 0;
        int[] pref_sum = new int[12];
        pref_sum[0] = 0;
        for(int i = 1;i<12;i++){
            pref_sum[i] = pref_sum[i-1] + days[i-1];
        }
        int arriveAl = pref_sum[Integer.parseInt(arriveAlice.substring(0,2)) - 1] + Integer.parseInt(arriveAlice.substring(3,5));
        int leaveAl = pref_sum[Integer.parseInt(leaveAlice.substring(0,2)) - 1] + Integer.parseInt(leaveAlice.substring(3,5));
        int arriveB = pref_sum[Integer.parseInt(arriveBob.substring(0,2)) - 1] + Integer.parseInt(arriveBob.substring(3,5));
        int leaveB = pref_sum[Integer.parseInt(leaveBob.substring(0,2)) - 1] + Integer.parseInt(leaveBob.substring(3,5));
        boolean[] check1 = new boolean[365];
        boolean[] check2 = new boolean[365];
        for(int i = arriveAl;i<= leaveAl;i++){
            check1[i-1] = true;
        }
        for(int i = arriveB;i <= leaveB;i++){
            check2[i-1] = true;
        }
        for(int i = 0;i<365;i++){
            if(check1[i] && check2[i]){
                days_spent++;
            }
        }
        return days_spent;
    }
}
```

## Solution 2

```java
class Solution {
    public int countDaysTogether(String arriveAlice, String leaveAlice, String arriveBob, String leaveBob) {
        int[] days = {31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};
        int days_spent = 0;
        int[] pref_sum = new int[12];
        pref_sum[0] = 0;
        for(int i = 1;i<12;i++){
            pref_sum[i] = pref_sum[i-1] + days[i-1];
        }
        int arriveAl = pref_sum[Integer.parseInt(arriveAlice.substring(0,2)) - 1] + Integer.parseInt(arriveAlice.substring(3,5));
        int leaveAl = pref_sum[Integer.parseInt(leaveAlice.substring(0,2)) - 1] + Integer.parseInt(leaveAlice.substring(3,5));
        int arriveB = pref_sum[Integer.parseInt(arriveBob.substring(0,2)) - 1] + Integer.parseInt(arriveBob.substring(3,5));
        int leaveB = pref_sum[Integer.parseInt(leaveBob.substring(0,2)) - 1] + Integer.parseInt(leaveBob.substring(3,5));
        int start = Math.max(arriveAl,arriveB);
        int end = Math.min(leaveAl,leaveB);
        days_spent = Math.max(0,end - start + 1);
        return days_spent;
    }
}
```
