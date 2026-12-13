---
id: 200
title: "Number of Islands"
difficulty: Medium
topic: graphs
language: Java
leetcode: https://leetcode.com/problems/number-of-islands/
solved: Sep 28, 2026, 23:11
---

# 200. Number of Islands

Medium · Java · [LeetCode](https://leetcode.com/problems/number-of-islands/)

**Solved:** Sep 28, 2026, 23:11 · **Runtime:** Beats 99.89%* · **Memory:** 52.46 MB

## Approach

(No notes written for this one yet — add your own thoughts here.)

## Solution

```java
class Solution {
    public int numIslands(char[][] grid) {
        int count = 0;
        int m = grid.length;
        int n = grid[0].length;
        for(int i = 0;i<m;i++){
            for(int j = 0;j<n;j++){
                if(grid[i][j] == '1'){
                    count++;
                    bfs(grid,i,j,m,n);
                }
            }
        }
        return count;
    }
    static void bfs(char[][] grid,int i,int j,int m,int n){
        if(i < 0 || j<0 || i>=m || j >= n || grid[i][j] == '0')
        return;
        grid[i][j] ='0';
        bfs(grid,i,j+1,m,n);
        bfs(grid,i+1,j,m,n);
        bfs(grid,i-1,j,m,n);
        bfs(grid,i,j-1,m,n);
    }
}
```
