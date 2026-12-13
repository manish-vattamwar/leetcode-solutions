---
id: 1200
title: "Minimum Absolute Difference"
difficulty: Easy
topic: sorting
language: Java
leetcode: https://leetcode.com/problems/minimum-absolute-difference/
solved: Oct 10, 2026, 15:37
---

# 1200. Minimum Absolute Difference

Easy · Java · [LeetCode](https://leetcode.com/problems/minimum-absolute-difference/)

**Solved:** Oct 10, 2026, 15:37 · **Runtime:** Beats 5.48%* · **Memory:** 83.71 MB

## Approach

(No notes written yet — add your own thoughts on this one.)

## Solution

```java
class Solution {
    public List<List<Integer>> minimumAbsDifference(int[] arr) {
        Arrays.sort(arr);
        List<List<Integer>> list = new ArrayList<>();
        int min = Integer.MAX_VALUE;
        int n = arr.length;
        for(int i = 0;i<n-1;i++){
            list.add(new ArrayList<>());
            list.get(i).add(arr[i]);
            list.get(i).add(arr[i+1]);
            if(arr[i+1] - arr[i] < min){
                min = arr[i+1] - arr[i];
            }
        }
        Iterator<List<Integer>> it = list.iterator();
        while(it.hasNext()){
            List<Integer> l = it.next();
            if(l.get(1) - l.get(0) != min){
                it.remove();
            }
        }
        return list;
    }
}
```
