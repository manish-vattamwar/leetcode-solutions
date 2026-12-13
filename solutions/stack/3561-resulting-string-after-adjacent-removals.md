---
id: 3561
title: "Resulting String After Adjacent Removals"
difficulty: Medium
topic: stack
language: Java
leetcode: https://leetcode.com/problems/resulting-string-after-adjacent-removals/
solved: Dec 05, 2026, 16:54
---

# 3561. Resulting String After Adjacent Removals

Medium · Java · [LeetCode](https://leetcode.com/problems/resulting-string-after-adjacent-removals/)

**Solved:** Dec 05, 2026, 16:54 · **Runtime:** Beats 28.44%* · **Memory:** 50.60 MB

## Approach

(No notes written yet — add your own thoughts on this one.)

## Solution 1 — first attempt (wrong approach)

```java
class Solution {
    public String resultingString(String s) {
        StringBuilder sb = new StringBuilder(s);
        while(true){
            int n = sb.length();
            boolean match = false;
            for(int i = 0;i<n-1;i++){
                if(Math.abs(sb.charAt(i)-sb.charAt(i+1)) == 1 || Math.abs(sb.charAt(i)-sb.charAt(i+1)) == 25){
                    sb.deleteCharAt(i);
                    sb.deleteCharAt(i);
                    match = true;
                    break;
                }
            }
            if(!match){
                break;
            }
        }
        return sb.toString();
    }
}
```

## Solution 2 — Stack  •  Accepted  •  Dec 05, 2026, 16:54  •  Runtime: Beats 28.44%* (307 ms)  •  Memory: 50.60 MB

```java
class Solution {
    public String resultingString(String s) {
        Stack<Character> stack = new Stack<>();
        for(int i = 0;i<s.length();i++){
            if(!stack.isEmpty()){
                char ch1 = stack.peek();
                if(Math.abs(ch1 - s.charAt(i)) == 1 || Math.abs(ch1 - s.charAt(i)) == 25){
                    stack.pop();
                }else{
                    stack.push(s.charAt(i));
                }
            }else{
                stack.push(s.charAt(i));
            }
        }
        StringBuilder sb = new StringBuilder();
        while(!stack.isEmpty()){
            sb.append(stack.pop());
        }
        return sb.reverse().toString();
    }
}
```
