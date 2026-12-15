class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        def count_downward(mat: list[list[int]]) -> int:
            m, n = len(mat), len(mat[0])
            dp = [[0] * n for _ in range(m)]
            total = 0

            for r in range(m - 1, -1, -1):
                for c in range(n):
                    if mat[r][c] == 1:
                        if r + 1 < m:
                            left = dp[r + 1][c - 1] if c - 1 >= 0 else 0
                            mid = dp[r + 1][c]
                            right = dp[r + 1][c + 1] if c + 1 < n else 0
                            dp[r][c] = 1 + min(left, mid, right)
                        else:
                            dp[r][c] = 1

                        if dp[r][c] > 1:
                            total += dp[r][c] - 1

            return total

        return count_downward(grid) + count_downward(grid[::-1])
