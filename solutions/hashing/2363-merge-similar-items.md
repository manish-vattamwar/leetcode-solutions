---
id: 2363
title: "Merge Similar Items"
difficulty: Easy
topic: hashing
language: Java
leetcode: https://leetcode.com/problems/merge-similar-items/
solved: Dec 01, 2026, 10:55
---

# 2363. Merge Similar Items

Easy · Java · [LeetCode](https://leetcode.com/problems/merge-similar-items/)

**Solved:** Dec 01, 2026, 10:55 · **Runtime:** Beats 84.44%* · **Memory:** 46.81 MB

## Approach

Solution 1: Tree map or hashmap and another sorted set.

Solution 2: Since constraints are small.

## Solution 1 — TreeMap  •  Dec 01, 2026, 10:38  •  Runtime: Beats 31.11%* (12 ms)  •  Memory: 46.88 MB

```java
class Solution {
    public List<List<Integer>> mergeSimilarItems(int[][] items1, int[][] items2) {
        // tree map or hashmap and another sorted set.
        TreeMap<Integer,Integer> map = new TreeMap<>();
        for(int[] arr : items1){
            map.put(arr[0],arr[1]);
        }
        for(int[] arr : items2){
            if(map.containsKey(arr[0])){
                map.put(arr[0],map.get(arr[0])+arr[1]);
            }else{
                map.put(arr[0],arr[1]);
            }
        }
        List<List<Integer>> ret = new ArrayList<>();
        int i = 0;
        for(int key : map.keySet()){
            int val = map.get(key);
            ret.add(new ArrayList<>());
            ret.get(i).add(key);
            ret.get(i).add(val);
            i++;
        }
        return ret;
    }
}
```

## Solution 2 — Array  •  Dec 01, 2026, 10:55  •  Runtime: Beats 84.44%* (4 ms)  •  Memory: 46.81 MB

```java
class Solution {
    public List<List<Integer>> mergeSimilarItems(int[][] items1, int[][] items2) {
        // since constraints are small
        int[] weights = new int[1000];
        for(int[] item : items1){
            weights[item[0] - 1] = item[1];
        }
        for(int[] item : items2){
            weights[item[0] - 1] += item[1];
        }
        List<List<Integer>> ret = new ArrayList<>();
        for(int i = 0;i<1000;i++){
            if(weights[i] > 0){
                List<Integer> temp = new ArrayList<>();
                temp.add(i+1);
                temp.add(weights[i]);
                ret.add(temp);
            }
        }
        return ret;
    }
}
```
