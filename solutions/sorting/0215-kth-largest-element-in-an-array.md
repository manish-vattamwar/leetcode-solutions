---
id: 215
title: "Kth Largest Element in an Array"
difficulty: Medium
topic: sorting
language: Java
leetcode: https://leetcode.com/problems/kth-largest-element-in-an-array/
solved: Oct 13, 2026, 00:33
---

# 215. Kth Largest Element in an Array

Medium · Java · [LeetCode](https://leetcode.com/problems/kth-largest-element-in-an-array/)

**Solved:** Oct 13, 2026, 00:33 · **Runtime:** Beats 44.44%* · **Memory:** 74.04 MB

## Approach

_No notes yet._

## Solution

```java
class Solution {
    public int findKthLargest(int[] nums, int k) {
        PriorityQueue<Integer> max_heap = new PriorityQueue<>();
        for(int i:nums){
            max_heap.add(i);
            if(max_heap.size() >k){
                max_heap.poll();
            }
        }
        return max_heap.poll();
    }
}
```
