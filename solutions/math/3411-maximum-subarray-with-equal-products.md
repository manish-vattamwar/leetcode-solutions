---
id: 3411
title: "Maximum Subarray With Equal Products"
difficulty: Easy
topic: math
language: Java
leetcode: https://leetcode.com/problems/maximum-subarray-with-equal-products/
solved: Nov 24, 2026
---

# 3411. Maximum Subarray With Equal Products

Easy · Java · [LeetCode](https://leetcode.com/problems/maximum-subarray-with-equal-products/)

**Solved:** Nov 24, 2026 · **Runtime:** — · **Memory:** —

## Approach

Intuition: brute force over every subarray, since the constraints are really small. Keep track of the product, lcm and gcd of the elements as the subarray grows; if the condition fails, break, and keep the max length every iteration.

GCD (Euclidean algorithm): for any two numbers a and b, a = q * b + r. Let a common divisor of both be d; d divides a and q * b, so it also divides r. By the same logic, all common divisors of a and b divide r as well.

So (a, b) and (b, r) have the same set of common divisors, which means the largest divisor of this identical set is also the same. Therefore gcd(a, b) = gcd(b, r).

LCM: use gcd(a, b) * lcm(a, b) = a * b.

Approach: nested for loop; check the condition and update max; for gcd, replace (a, b) with (b, r) until b becomes 0 and return a; for lcm, use the relationship above.

The break in the inner loop is “not really necessary.”

## Solution

```java
class Solution {
    public int maxLength(int[] nums) {
        //brute force
        int max = 1;
        int n = nums.length;
        for(int i = 0;i<n-1;i++){
            int pro = nums[i];
            int lcm = nums[i];
            int gcd = nums[i];
            for(int j = i+1;j<n;j++){
                pro *= nums[j];
                lcm = Lcm(lcm,nums[j]);
                gcd = Gcd(gcd,nums[j]);
                if(pro == lcm * gcd){
                    max = Math.max(max,j - i + 1);
                }else{
                    break;//not really necessary.
                }
            }
        }
        return max;
    }
    public static int Lcm(int a,int b) {
        return Math.abs((a / Gcd(a, b)) * b);
    }
    public static int Gcd(int a,int b) {
        while (b != 0) {
            int temp = b;
            b = a % b;
            a = temp;
        }
        return a;
    }
}
```
