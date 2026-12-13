---
id: 54
title: "Spiral Matrix"
difficulty: Medium
topic: arrays
language: Java
leetcode: https://leetcode.com/problems/spiral-matrix/
solved: Sep 27, 2026, 17:20
---

# 54. Spiral Matrix

Medium · Java · [LeetCode](https://leetcode.com/problems/spiral-matrix/)

**Solved:** Sep 27, 2026, 17:20 · **Runtime:** Beats 100.00%* · **Memory:** 43.18 MB

## Approach

dir 1/2/3/4 = right / down / left / up — four shrinking boundaries (up, down, left, right) that tighten every time a direction finishes a full pass.

Loop continues until list.size() fills the whole matrix. When a boundary is hit, step back one, tighten that boundary inward, switch to the next direction.

## Solution

```java
class Solution {
    public List<Integer> spiralOrder(int[][] matrix) {
        List<Integer> list = new ArrayList<>();
        int up = -1,left = -1,right = matrix[0].length,down = matrix.length;
        int i = 0,j = 0;
        int dir = 1;
        while(list.size() != matrix.length * matrix[0].length){
            if(dir == 1){
                if(j == right){
                    i++; j--; up++; dir = 2;
                } else {
                    list.add(matrix[i][j]); j++;
                }
            }
            else if(dir == 2){
                if(i == down){
                    j--; i--; right--; dir = 3;
                } else {
                    list.add(matrix[i][j]); i++;
                }
            }
            else if(dir == 3){
                if(j == left){
                    i--; j++; down--; dir = 4;
                } else {
                    list.add(matrix[i][j]); j--;
                }
            }
            else{
                if(i == up){
                    i++; j++; left++; dir = 1;
                } else {
                    list.add(matrix[i][j]); i--;
                }
            }
        }
        return list;
    }
}
```
