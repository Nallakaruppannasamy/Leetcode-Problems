class Solution:
    def cherryPickup(self, grid: list[list[int]]) -> int:
        n = len(grid)
        NEG_INF = float('-inf')
        dp = [[NEG_INF] * n for _ in range(n)]
        dp[0][0] = grid[0][0]

        for t in range(1, 2 * n - 1):
            curr = [[NEG_INF] * n for _ in range(n)]
            r_min = max(0, t - (n - 1))
            r_max = min(n - 1, t)

            for r1 in range(r_min, r_max + 1):
                c1 = t - r1
                if grid[r1][c1] == -1:
                    continue

                for r2 in range(r1, r_max + 1):
                    c2 = t - r2
                    if grid[r2][c2] == -1:
                        continue

                    best_prev = dp[r1][r2]
                    if r1 > 0:
                        best_prev = max(best_prev, dp[r1 - 1][r2])
                    if r2 > 0:
                        best_prev = max(best_prev, dp[r1][r2 - 1])
                    if r1 > 0 and r2 > 0:
                        best_prev = max(best_prev, dp[r1 - 1][r2 - 1])

                    if best_prev == NEG_INF:
                        continue

                    cherries = grid[r1][c1] if r1 == r2 else grid[r1][c1] + grid[r2][c2]
                    curr[r1][r2] = best_prev + cherries

            dp = curr

        return max(0, dp[n - 1][n - 1])