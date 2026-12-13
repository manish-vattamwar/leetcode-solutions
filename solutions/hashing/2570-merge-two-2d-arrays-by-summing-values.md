---
id: 2570
title: "Merge Two 2D Arrays by Summing Values"
difficulty: Easy
topic: hashing
language: Java
leetcode: https://leetcode.com/problems/merge-two-2d-arrays-by-summing-values/
solved: Oct 05, 2026, 23:05
---

# 2570. Merge Two 2D Arrays by Summing Values

Easy · Java · [LeetCode](https://leetcode.com/problems/merge-two-2d-arrays-by-summing-values/)

**Solved:** Oct 05, 2026, 23:05 · **Runtime:** Beats 88.34%* · **Memory:** 46.76 MB

## Approach

No notes added yet.

## Solution

```java
import java.util.*;
class Solution {
    public int[][] mergeArrays(int[][] nums1, int[][] nums2) {
        List<int[]> res = new ArrayList<>();
        int i = 0, j = 0;
        int n = nums1.length, m = nums2.length;
        while (i < n && j < m) {
            if (nums1[i][0] == nums2[j][0]) {
                res.add(new int[]{nums1[i][0], nums1[i][1] + nums2[j][1]});
                i++;
                j++;
            } else if (nums1[i][0] < nums2[j][0]) {
                res.add(nums1[i]);
                i++;
            } else {
                res.add(nums2[j]);
                j++;
            }
        }
        while (i < n) {
            res.add(nums1[i]);
            i++;
        }
        while (j < m) {
            res.add(nums2[j]);
            j++;
        }
        return res.toArray(new int[res.size()][]);
    }
}
```
