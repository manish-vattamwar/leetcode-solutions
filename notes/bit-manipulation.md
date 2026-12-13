# Bit manipulation notes (Java)

Notes from working through bit tricks for LeetCode. Everything here is something I worked out by hand first, so the mistakes are included on purpose.

## Shifts

A shift moves every bit by some number of positions. Each position is worth a power of 2, so:

- `x << k` is `x * 2^k`
- `x >> k` is `x / 2^k`, truncated

```java
5 << 1   // 101 -> 1010 = 10
5 << 2   // 101 -> 10100 = 20
20 >> 1  // 10100 -> 1010 = 10
20 >> 2  // 10100 -> 101 = 5
```

Use `x << k` for integers. `x * Math.pow(2, k)` returns a double, needs a cast, and is slower.

`1 << i` builds a mask with only bit `i` set. Almost every trick below starts from that.

## Precedence trap

In Java, `==` and `!=` bind tighter than `&`. So `n & (1 << 3) != 0` does not mean what it looks like. Always wrap the AND:

```java
(n & (1 << 3)) != 0
```

## The core toolkit

| Job | Expression |
|---|---|
| Check bit i | `(x & (1 << i)) != 0` |
| Set bit i | `x \| (1 << i)` |
| Clear bit i | `x & ~(1 << i)` |
| Toggle bit i | `x ^ (1 << i)` |
| Isolate lowest set bit | `x & -x` |
| Clear lowest set bit | `x & (x - 1)` |

Why check works: `n & mask` is zero everywhere except where both bits are 1. If bit i is set the result is `1 << i` (for example 8, not 1), so compare against 0 instead of 1.

Why clear needs `~`: the mask has to be all 1s except at position i. In 8 bits, `~(1 << 2)` is `11111011`.

My mistake here: I wrote `x & -x` for "clear bit i". That expression isolates the lowest set bit, which is the opposite job. Pick the operator for the job, not the one I used last.

## Why x & (x - 1) works

Subtracting 1 flips the lowest set bit and every zero below it. The AND then clears that one bit and leaves everything above it alone.

```
n     = 1100
n - 1 = 1011
n & (n - 1) = 1000
```

### Power of two

A power of two has exactly one set bit, so clearing it leaves 0. Zero needs its own guard. `Integer.MIN_VALUE` also passes the bit test, so `n > 0` rules it out too.

```java
boolean isPowerOfTwo(int n) {
    return n > 0 && (n & (n - 1)) == 0;
}
```

### Count set bits

Each pass removes one 1, so the loop runs once per set bit.

```java
int countSetBits(int n) {
    int count = 0;
    while (n != 0) {
        n &= (n - 1);
        count++;
    }
    return count;
}
```

Trace for 12: `1100` becomes `1000`, then `0000`. Two passes, answer 2.

## XOR

- `x ^ x = 0`
- `x ^ 0 = x`
- Order doesn't matter, because XOR is commutative and associative.

### Single Number (LeetCode 136)

Every value appears twice except one. XOR everything. The pairs cancel and the single is left.

```java
int singleNumber(int[] nums) {
    int result = 0;
    for (int x : nums) result ^= x;
    return result;
}
```

Trace for `[4, 1, 2, 1, 2]`: result goes 4, 5, 7, 6, 4. The running value is only clean at the end, which is fine.

### Single Number III (LeetCode 260)

Two values appear once, the rest twice. XORing everything gives `a ^ b`, which is neither value alone. But a 1 bit in `a ^ b` means a and b differ at that position.

1. XOR everything to get `diff = a ^ b`.
2. Isolate one set bit of `diff` with `diff & -diff`.
3. Split the array by whether that bit is set. a and b land in different groups. Each pair stays together, so it cancels inside its group.
4. XOR within each group to get a and b.

```java
int[] singleNumberIII(int[] nums) {
    int diff = 0;
    for (int x : nums) diff ^= x;

    int lowBit = diff & -diff;

    int a = 0, b = 0;
    for (int x : nums) {
        if ((x & lowBit) != 0) {
            a ^= x;
        } else {
            b ^= x;
        }
    }
    return new int[]{a, b};
}
```

Example `[1, 2, 1, 3, 2, 5]`: `diff = 3 ^ 5 = 6` (`110`), `lowBit = 2`. Group with bit 2 set is `2, 2, 3`, the other is `1, 1, 5`. Result is 3 and 5.

`-diff` works because two's complement flips every bit above the lowest set bit and keeps that bit and the zeros below it. For 6, `-6` ends in `...11010`, and `110 & ...11010 = 010`.

## Still to do

- Two's complement properly, and `>>` vs `>>>` in Java.
- Counting Bits (LeetCode 338). Open question: can the answer for n reuse the answer for a smaller number?
- Bitmasks for subsets.
- A problem ladder from Easy to Medium.
