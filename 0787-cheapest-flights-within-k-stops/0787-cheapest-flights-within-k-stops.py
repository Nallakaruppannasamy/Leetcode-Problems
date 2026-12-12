class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
        prices = [float('inf')] * n
        prices[src] = 0

        for _ in range(k + 1):
            temp_prices = prices[:]
            for u, v, cost in flights:
                if prices[u] != float('inf') and prices[u] + cost < temp_prices[v]:
                    temp_prices[v] = prices[u] + cost
            prices = temp_prices

        return -1 if prices[dst] == float('inf') else prices[dst]