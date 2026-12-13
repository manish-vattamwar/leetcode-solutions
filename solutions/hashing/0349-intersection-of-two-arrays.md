---
id: 349
title: "Intersection of Two Arrays"
difficulty: Easy
topic: hashing
language: Java
leetcode: https://leetcode.com/problems/intersection-of-two-arrays/
solved: Nov 06, 2026, 17:27
---

# 349. Intersection of Two Arrays

Easy · Java · [LeetCode](https://leetcode.com/problems/intersection-of-two-arrays/)

**Solved:** Nov 06, 2026, 17:27 · **Runtime:** Beats 52.42%* · **Memory:** 44.49 MB

## Approach

_No notes yet._

## Solution

```java
class Solution {
    public int[] intersection(int[] nums1, int[] nums2) {
        HashSet<Integer> set1 = new HashSet<>();
        HashSet<Integer> set2 = new HashSet<>();
        for(int i = 0;i<nums1.length;i++){
            set1.add(nums1[i]);
        }
        for(int i = 0;i<nums2.length;i++){
            if(set1.contains(nums2[i])){
                set2.add(nums2[i]);
            }
        }
        int[] arr = new int[set2.size()];
        int i = 0;
        for(int num : set2){
            arr[i++] = num;
        }
        return arr;
    }
}
```
