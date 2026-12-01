from collections import Counter

class Solution:
    def rearrangeBarcodes(self, barcodes: list[int]) -> list[int]:
        n = len(barcodes)
        counts = Counter(barcodes)
        max_num = max(counts, key=counts.get)
        
        res = [0] * n
        idx = 0
        
        for _ in range(counts.pop(max_num)):
            res[idx] = max_num
            idx += 2
            
        for num, count in counts.items():
            for _ in range(count):
                if idx >= n:
                    idx = 1
                res[idx] = num
                idx += 2
                
        return res