---
id: 1352
title: "Product of the Last K Numbers"
difficulty: Medium
topic: design
language: Java
leetcode: https://leetcode.com/problems/product-of-the-last-k-numbers/
solved: Nov 23, 2026, 12:39
---

# 1352. Product of the Last K Numbers

Medium · Java · [LeetCode](https://leetcode.com/problems/product-of-the-last-k-numbers/)

**Solved:** Nov 23, 2026, 12:39 · **Runtime:** Beats 70.76%* · **Memory:** 84.52 MB

## Approach

(No notes written yet — add your own thoughts on this one.)

## Solution

```java
class ProductOfNumbers {
    List<Integer> list;
    public ProductOfNumbers() {
        list = new ArrayList<>();
        list.add(1);
    }
    public void add(int num) {
        if(num == 0){
            list.clear();
            list.add(1);
        }else{
            list.add(list.get(list.size() - 1) * num);
        }
    }
    public int getProduct(int k) {
        int n = list.size();
        if(k >= n){
            return 0;
        }
        return list.get(n - 1) / list.get(n - k  - 1);
    }
}
/**
* Your ProductOfNumbers object will be instantiated and called as such:
* ProductOfNumbers obj = new ProductOfNumbers();
* obj.add(num);
* int param_2 = obj.getProduct(k);
*/
```
