from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        counts = sorted(Counter(s).values())
        d = len(counts) - k
        if d <= 0:
            return 0
        return sum(counts[:d])