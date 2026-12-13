---
id: 2389
title: "Longest Subsequence With Limited Sum"
difficulty: Easy
topic: sorting
language: Java
leetcode: https://leetcode.com/problems/longest-subsequence-with-limited-sum/
solved: Nov 07, 2026, 22:22
---

# 2389. Longest Subsequence With Limited Sum

Easy · Java · [LeetCode](https://leetcode.com/problems/longest-subsequence-with-limited-sum/)

**Solved:** Nov 07, 2026, 22:22 · **Runtime:** Beats 64.71%* · **Memory:** 46.74 MB

## Approach

_No notes yet._

## Solution

```java
class Solution {
    public int[] answerQueries(int[] nums, int[] queries) {
        int n = nums.length;
        int m = queries.length;
        int[] ans = new int[m];
        Arrays.sort(nums);
        for(int i = 1;i<n;i++){
            nums[i] += nums[i - 1];
        }
        for(int i = 0;i<m;i++){
            int low = 0;
            int high = n - 1;
            while(low <= high){
                int mid = low + (high - low)/2;
                if(nums[mid] <= queries[i]){
                    low = mid + 1;
                    ans[i] = mid + 1;
                }else{
                    high = mid - 1;
                }
            }
        }
        return ans;
    }
}
```
