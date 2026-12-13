---
id: 121
title: "Best Time to Buy and Sell Stock"
difficulty: Easy
topic: arrays
language: Java
leetcode: https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
solved: Sep 28, 2026, 23:23
---

# 121. Best Time to Buy and Sell Stock

Easy · Java · [LeetCode](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/)

**Solved:** Sep 28, 2026, 23:23 · **Runtime:** Beats 99.94%* · **Memory:** 94.66 MB

## Approach

Find the profits for min up until this instance and keep track of the max one and change the min if a better one found.

## Solution

```java
class Solution {
    public int maxProfit(int[] prices) {
        int min = prices[0];
        int max = 0;
        for(int i:prices){
            if(i<min){
                min = i;
            }else{
                if((i - min) > max){
                    max = i - min;
                }
            }
        }
        return max;
    }
}
```
