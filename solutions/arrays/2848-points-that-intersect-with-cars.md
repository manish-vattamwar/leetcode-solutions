---
id: 2848
title: "Points That Intersect With Cars"
difficulty: Easy
topic: arrays
language: Java
leetcode: https://leetcode.com/problems/points-that-intersect-with-cars/
solved: Nov 20, 2026, 17:20
---

# 2848. Points That Intersect With Cars

Easy · Java · [LeetCode](https://leetcode.com/problems/points-that-intersect-with-cars/)

**Solved:** Nov 20, 2026, 17:20 · **Runtime:** Beats 93.16%* · **Memory:** 45.89 MB (Approach 2)

## Approach

When a car starts, increment the index.

When a car ends, decrement the next index.

If found > 0, there is a car present at this index.

## Solution — Approach 1: Boolean array

```java
class Solution {
    public int numberOfPoints(List<List<Integer>> nums) {
        boolean[] line = new boolean[100];
        int count = 0;
        for(List<Integer> l : nums){
            int start = l.get(0);
            int end = l.get(1);
            for(int i = start;i <= end;i++){
                if(!line[i - 1]){
                    count++;
                    line[i - 1] = true;
                }
            }
        }
        return count;
    }
}
```

## Solution — Approach 2: Difference array

```java
class Solution {
    public int numberOfPoints(List<List<Integer>> nums) {
        int[] arr = new int[102];
        // when a car starts increment the index
        // when a car ends the decrement the next index
        for(List<Integer> num : nums){
            int start = num.get(0);
            int end = num.get(1);
            arr[start]++;
            arr[end + 1]--;
        }
        int count = 0;
        int found = 0;
        for(int i = 0;i<102;i++){
            found += arr[i];
            if(found > 0){
                count++;// if found > 0 means theres a car present at this index
            }
        }
        return count;
    }
}
```
