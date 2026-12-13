---
id: 451
title: "Sort Characters By Frequency"
difficulty: Medium
topic: hashing
language: Java
leetcode: https://leetcode.com/problems/sort-characters-by-frequency/
solved: Dec 11, 2026, 17:32
---

# 451. Sort Characters By Frequency

Medium · Java · [LeetCode](https://leetcode.com/problems/sort-characters-by-frequency/)

**Solved:** Dec 11, 2026, 17:32 · **Runtime:** Beats 48.88%* · **Memory:** 45.71 MB

## Approach

(No notes written yet — add your own thoughts on this one.)

## Solution — Approach 1

```java
class Solution {
    public String frequencySort(String s) {
        Map<Character,Integer> map = new HashMap<>();
        for(char ch : s.toCharArray()){
            map.put(ch,map.getOrDefault(ch,0)+1);
        }
        Map<Character,Integer> sortedMap = SortByValues(map);
        StringBuilder sb = new StringBuilder();
        for(char ch : sortedMap.keySet()){
            sb.repeat(ch,sortedMap.get(ch));
        }
        return sb.toString();
    }
    static Map<Character,Integer> SortByValues(Map<Character,Integer> map){
        List<Map.Entry<Character,Integer>> list = new LinkedList<>(map.entrySet());
        list.sort((o1,o2) -> o1.getValue().compareTo(o2.getValue()));
        Map<Character,Integer> res = new LinkedHashMap<>();
        List<Map.Entry<Character,Integer>> list1 = list.reversed();
        for(Map.Entry<Character,Integer> l : list1){
            res.put(l.getKey(),l.getValue());
        }
        return res;
    }
}
```

## Solution — Approach 2

```java
class Solution {
    public String frequencySort(String s) {
        Map<Character,Integer> map = new HashMap<>();
        for(char ch : s.toCharArray()){
            map.put(ch,map.getOrDefault(ch,0)+1);
        }
        Map<Character,Integer> sortedMap = SortByValues(map);
        StringBuilder sb = new StringBuilder();
        for(char ch : sortedMap.keySet()){
            sb.repeat(ch,sortedMap.get(ch));
        }
        return sb.toString();
    }
    static Map<Character,Integer> SortByValues(Map<Character,Integer> map){
        List<Map.Entry<Character,Integer>> list = new LinkedList<>(map.entrySet());
        list.sort((o1,o2) -> o2.getValue().compareTo(o1.getValue()));
        Map<Character,Integer> res = new LinkedHashMap<>();
        for(Map.Entry<Character,Integer> l : list){
            res.put(l.getKey(),l.getValue());
        }
        return res;
    }
}
```

## Solution — Approach 3 (accepted)

```java
class Solution {
    public String frequencySort(String s) {
        Map<Character,Integer> map = new HashMap<>();
        for(char ch : s.toCharArray()){
            map.put(ch,map.getOrDefault(ch,0)+1);
        }
        List<Character> list = new ArrayList<>(map.keySet());
        list.sort((o1,o2) -> map.get(o2).compareTo(map.get(o1)));
        StringBuilder sb = new StringBuilder();
        for(char l : list){
            sb.repeat(l,map.get(l));
        }
        return sb.toString();
    }
}
```
