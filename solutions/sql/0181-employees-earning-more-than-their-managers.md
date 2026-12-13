---
id: 181
title: "Employees Earning More Than Their Managers"
difficulty: Easy
topic: sql
language: SQL
leetcode: https://leetcode.com/problems/employees-earning-more-than-their-managers/
solved: Sep 29, 2026, 23:34
---

# 181. Employees Earning More Than Their Managers

Easy · SQL · [LeetCode](https://leetcode.com/problems/employees-earning-more-than-their-managers/)

**Solved:** Sep 29, 2026, 23:34 · **Runtime:** Beats 68.63%* · **Memory:** —

## Approach

(No notes written yet — add your own thoughts on this one.)

## Solution

```sql
/* Write your PL/SQL query statement below */
SELECT a.name AS Employee FROM Employee a,Employee b
WHERE a.managerId = b.id AND a.salary > b.salary
```
