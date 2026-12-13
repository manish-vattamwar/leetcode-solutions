---
id: 3736
title: "Minimum Moves to Equal Array Elements III"
difficulty: TBD
topic: math
language: Java
leetcode: https://leetcode.com/problems/minimum-moves-to-equal-array-elements-iii/
solved: Nov 03, 2026, 08:19
---

# 3736. Minimum Moves to Equal Array Elements III

TBD · Java · [LeetCode](https://leetcode.com/problems/minimum-moves-to-equal-array-elements-iii/)

**Solved:** Nov 03, 2026, 08:19 · **Runtime:** — · **Memory:** —

## Approach

finding the max element

finding the moves

Finding the max element

## Solution 1 — •   Runtime: —   •   Memory:

```java
class Solution {
    public int minMoves(int[] nums) {
        //finding the max element
        int max = 0;
        for(int num:nums){
            if(num > max){
                max = num;
            }
        }
        //finding the moves
        int moves = 0;
        for(int i = 0;i<nums.length;i++){
            moves += max - nums[i];
        }
        return moves;
    }
}
```

## Solution 2 — •   Runtime: Beats 98.02%*   •   Memory: 45.92 MB

```java
class Solution {
    public int minMoves(int[] nums) {
        //finding the max element
        int max = 0;
        int sum = 0;
        for(int num : nums){
            if(num > max){
                max = num;
            }
            sum += num;
        }
        return max * nums.length - sum;
    }
}
```
