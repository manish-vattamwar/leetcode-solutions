---
id: 1357
title: "Apply Discount Every n Orders"
difficulty: Medium
topic: design
language: Java
leetcode: https://leetcode.com/problems/apply-discount-every-n-orders/
solved: Nov 30, 2026, 15:51
---

# 1357. Apply Discount Every n Orders

Medium · Java · [LeetCode](https://leetcode.com/problems/apply-discount-every-n-orders/)

**Solved:** Nov 30, 2026, 15:51 · **Runtime:** Beats 50.00%* · **Memory:** 85.97 MB

## Approach

_No notes yet._

## Solution

```java
class Cashier {
    int n;
    int discount;
    int count;
    HashMap<Integer,Integer> map = new HashMap<>();
    public Cashier(int n, int discount, int[] products, int[] prices) {
        this.n = n;
        this.discount = discount;
        count = 1;
        for(int i = 0;i<products.length;i++){
            map.put(products[i],prices[i]);
        }
    }
    public double getBill(int[] product, int[] amount) {
        int m = product.length;
        double bill = 0;
        for(int i = 0;i<m;i++){
            bill += (double) map.get(product[i]) * amount[i];
        }
        if(count % n == 0){
            bill = bill * ((double) (100-discount))/100;
        }
        count++;
        return bill;
    }
}
/**
* Your Cashier object will be instantiated and called as such:
* Cashier obj = new Cashier(n, discount, products, prices);
* double param_1 = obj.getBill(product,amount);
*/
```
