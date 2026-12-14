from collections import Counter

class Solution:
    def frequencySort(self, s: str) -> str:
        counts = Counter(s)
        return "".join(char * freq for char, freq in counts.most_common())