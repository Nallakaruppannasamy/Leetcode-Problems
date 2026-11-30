class Solution:
    def longestIncreasingPath(self, matrix: list[list[int]]) -> int:
        if not matrix or not matrix[0]:
            return 0
            
        m, n = len(matrix), len(matrix[0])
        memo = [[0] * n for _ in range(m)]
        directions = ((1, 0), (-1, 0), (0, 1), (0, -1))
        
        def dfs(r: int, c: int) -> int:
            if memo[r][c]:
                return memo[r][c]
                
            best = 1
            curr_val = matrix[r][c]
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and matrix[nr][nc] > curr_val:
                    best = max(best, 1 + dfs(nr, nc))
                    
            memo[r][c] = best
            return best
            
        return max(dfs(r, c) for r in range(m) for c in range(n))