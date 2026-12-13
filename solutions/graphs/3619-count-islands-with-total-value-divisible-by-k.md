---
id: 3619
title: "Count Islands With Total Value Divisible by K"
difficulty: Medium
topic: graphs
language: Java
leetcode: https://leetcode.com/problems/count-islands-with-total-value-divisible-by-k/
solved: Oct 26, 2026, 17:04 – 17:49
---

# 3619. Count Islands With Total Value Divisible by K

Medium · Java · [LeetCode](https://leetcode.com/problems/count-islands-with-total-value-divisible-by-k/)

**Solved:** Oct 26, 2026, 17:04 – 17:49 · **Runtime:** — · **Memory:** —

## Approach

This uses recursion with a void-returning traversal, since returning the sum from each call would send a value for every incorrect traversal.

I used a list to manage this issue.

I had issues with the sum being 0 and the count increasing, and in other cases the sum was greater than the int range.

This is the second approach. It uses a queue of int arrays to keep track of the indices.

Same as the first approach, but I removed the list and summed directly into a static variable.

In the first approach, when I was using an int return type for trav, I could have just returned 0 for the wrong instance.

I also thought of making it a global variable, but then I thought of the BFS approach (the second one). This one seems much faster.

## Solution 1 — •   Runtime: Beats 12.94%*   •   Memory: 118.42 MB

```java
/*
this is using recursion used void type for travesral since it would send the sum for every incorrect traversal.
used a list to manage this issue
had issues with sum being 0 and increasing count and another cases where sum is
greater than int range.
*/
class Solution {
    public int countIslands(int[][] grid, int k) {
        int count = 0;
        int n = grid.length;
        int m = grid[0].length;
        for(int i = 0;i<n;i++){
            for(int j = 0;j<m;j++){
                if(grid[i][j] > 0){
                    List<Integer> list = new ArrayList<>();
                    long sum = 0;
                    trav(grid,i,j,n,m,list);
                    for(int l : list){
                        sum = sum + (long) l;
                    }
                    if(sum != 0 && sum % k == 0){
                        count++;
                    }
                }
            }
        }
        return count;
    }
    static void trav(int[][] grid,int i,int j,int row,int col,List<Integer> list){
        if(i < 0 || i >= row || j < 0 || j >= col || grid[i][j] == 0){
            return;
        }
        list.add(grid[i][j]);
        grid[i][j] = 0;
        trav(grid,i+1,j,row,col,list);
        trav(grid,i-1,j,row,col,list);
        trav(grid,i,j+1,row,col,list);
        trav(grid,i,j-1,row,col,list);
    }
}
```

## Solution 2 — •   Runtime: Beats 5.10%*   •   Memory: 106.68 MB

```java
class Solution {
    public int countIslands(int[][] grid, int k) {
        int n = grid.length;
        int m = grid[0].length;
        int count = 0;
        boolean[][] visited = new boolean[n][m];
        long sum = 0;
        for(int i = 0;i<n;i++){
            for(int j = 0;j<m;j++){
                if(grid[i][j] > 0 && !visited[i][j]){
                    sum = bfs(grid,visited,i,j);
                    System.out.println(sum);
                    if(sum != 0 && sum % k == 0){
                        count++;
                    }
                }
            }
        }
        return count;
    }
    static long bfs(int[][] grid,boolean[][] visited,int i,int j){
        Queue<int[]> que = new ArrayDeque<>();
        long sum = 0;
        int[] dirx = {0,1,0,-1};
        int[] diry = {1,0,-1,0};
        visited[i][j] = true;
        que.add(new int[]{i,j});
        while(!que.isEmpty()){
            int[] arr = que.poll();
            int x = arr[0];
            int y = arr[1];
            sum += grid[x][y];
            for(int d = 0;d<4;d++){
                int X = x + dirx[d];
                int Y = y + diry[d];
                if(isValid(grid,X,Y) && !visited[X][Y]){
                    visited[X][Y] = true;
                    que.add(new int[]{X,Y});
                }
            }
        }
        return sum;
    }
    static boolean isValid(int[][] grid,int i,int j){
        int n = grid.length;
        int m = grid[0].length;
        return i >=0 && j >=0 && i < n && j < m && grid[i][j] > 0;
    }
}
```

## Solution 3 — •   Runtime: Beats 74.12%*   •   Memory: 113.11 MB

```java
/*
same as first approach but removed a list to sum
in the first approach when i was using int return type for trav i could have jsut returned 0 for the wrong instance i also thought of initializing it as global variable then but thought of bfs approach which is the second one but this seems much faster than that.
*/
class Solution {
    static long sum = 0;
    public int countIslands(int[][] grid, int k) {
        int count = 0;
        int n = grid.length;
        int m = grid[0].length;
        for(int i = 0;i<n;i++){
            for(int j = 0;j<m;j++){
                if(grid[i][j] > 0){
                    trav(grid,i,j,n,m);
                    if(sum != 0 && sum % k == 0){
                        count++;
                    }
                    sum = 0;
                }
            }
        }
        return count;
    }
    static void trav(int[][] grid,int i,int j,int row,int col){
        if(i < 0 || i >= row || j < 0 || j >= col || grid[i][j] == 0){
            return;
        }
        sum += grid[i][j];
        grid[i][j] = 0;
        trav(grid,i+1,j,row,col);
        trav(grid,i-1,j,row,col);
        trav(grid,i,j+1,row,col);
        trav(grid,i,j-1,row,col);
    }
}
```
