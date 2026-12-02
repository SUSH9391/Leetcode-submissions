import math


class Solution:

    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        lcm_ab = math.lcm(a, b)
        lcm_bc = math.lcm(b, c)
        lcm_ac = math.lcm(a, c)
        lcm_abc = math.lcm(lcm_ab, c)

        def count_ugly(x: int) -> int:
            return (
                x // a
                + x // b
                + x // c
                - x // lcm_ab
                - x // lcm_bc
                - x // lcm_ac
                + x // lcm_abc
            )

        lo, hi = 1, 2 * 10**9
        while lo < hi:
            mid = lo + (hi - lo) // 2
            if count_ugly(mid) >= n:
                hi = mid
            else:
                lo = mid + 1

        return lo
