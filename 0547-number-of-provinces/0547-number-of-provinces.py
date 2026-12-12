from typing import List

class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        n = len(isConnected)
        visited = [False] * n
        
        def dfs(city: int) -> None:
            for neighbor in range(n):
                if isConnected[city][neighbor] == 1 and not visited[neighbor]:
                    visited[neighbor] = True
                    dfs(neighbor)
                    
        provinces = 0
        for i in range(n):
            if not visited[i]:
                provinces += 1
                visited[i] = True
                dfs(i)
                
        return provinces