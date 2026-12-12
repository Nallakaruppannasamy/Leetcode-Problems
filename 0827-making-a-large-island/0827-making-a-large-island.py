class Solution:
    def largestIsland(self, grid: list[list[int]]) -> int:
        n = len(grid)
        island_area = {}
        island_id = 2
        directions = ((1, 0), (-1, 0), (0, 1), (0, -1))

        def dfs(r: int, c: int, idx: int) -> int:
            stack = [(r, c)]
            grid[r][c] = idx
            area = 0
            while stack:
                cr, cc = stack.pop()
                area += 1
                for dr, dc in directions:
                    nr, nc = cr + dr, cc + dc
                    if 0 <= nr < n and 0 <= nc < n and grid[nr][nc] == 1:
                        grid[nr][nc] = idx
                        stack.append((nr, nc))
            return area

        max_area = 0
        for r in range(n):
            for c in range(n):
                if grid[r][c] == 1:
                    area = dfs(r, c, island_id)
                    island_area[island_id] = area
                    if area > max_area:
                        max_area = area
                    island_id += 1

        for r in range(n):
            for c in range(n):
                if grid[r][c] == 0:
                    seen = set()
                    total = 1
                    for dr, dc in directions:
                        nr, nc = r + dr, c + dc
                        if 0 <= nr < n and 0 <= nc < n and grid[nr][nc] > 1:
                            nid = grid[nr][nc]
                            if nid not in seen:
                                seen.add(nid)
                                total += island_area[nid]
                    if total > max_area:
                        max_area = total

        return max_area