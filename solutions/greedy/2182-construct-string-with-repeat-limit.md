---
id: 2182
title: "Construct String With Repeat Limit"
difficulty: Medium
topic: greedy
language: Java
leetcode: https://leetcode.com/problems/construct-string-with-repeat-limit/
solved: Nov 25, 2026, 16:20
---

# 2182. Construct String With Repeat Limit

Medium · Java · [LeetCode](https://leetcode.com/problems/construct-string-with-repeat-limit/)

**Solved:** Nov 25, 2026, 16:20 · **Runtime:** Beats 33.95%* · **Memory:** 47.04 MB

## Approach

first find the frequencies of each character using a hash map

use a stringbuilder to create the result

check for lexicographically largest characters from the map keys

check if the key value is greater than repeatLimit or less than

if it's less just append it into result and remove from the map

if more then append only repeatLimit amount of chars then append the next lexicographically viable character(1) decrease the value then check the condition again.

to get the largest character always using a priority queue using an array is not viable since you need to remove elements and search for the next character.

do it with a frequency array implementation next time.

## Solution

```java
class Solution {
    public String repeatLimitedString(String s, int repeatLimit) {
        // first find the frequencies of each character using a hash map
        // use a stringbuilder to create the result
        // check for lexicographically largest characters from the map keys
        // check if the key value is greater than repeatLimit or less than
        // if its less just append it into result and remove from the map
        // if more then append only repeatLimit amount of chars then append the next lexicographically viable character(1) decrease the value then check the condition again.
        // to get the largest character always using a priority queue using an array is not viable since u need to remove elements and search for the next character.
        int n = s.length();
        HashMap<Character,Integer> map = new HashMap<>();
        PriorityQueue<Character> maxHeap = new PriorityQueue<>(Collections.reverseOrder());
        for(char c : s.toCharArray()){
            if(map.containsKey(c)){
                int val = map.get(c);
                map.put(c,val+1);
            }else{
                map.put(c,1);
                maxHeap.offer(c);
            }
        }
        StringBuilder sb = new StringBuilder();
        while(!maxHeap.isEmpty()){
            char ch = maxHeap.poll();
            int val = map.get(ch);
            while(val != 0){
                if(val <= repeatLimit){
                    sb.repeat(ch,val);
                    val = 0;
                }else{
                    if(maxHeap.isEmpty()){
                        sb.repeat(ch,repeatLimit);
                        val = 0;
                    }else{
                        char ch1 = maxHeap.peek();
                        sb.repeat(ch,repeatLimit);
                        val -= repeatLimit;
                        sb.append(ch1);
                        int val1 = map.get(ch1);
                        val1--;
                        if(val1 == 0){
                            map.remove(ch1);
                            maxHeap.remove(ch1);
                        }else{
                            map.put(ch1,val1);
                        }
                    }
                }
            }
        }
        return sb.toString();
        // do it with a frequency array implentation next time.
    }
}
```
