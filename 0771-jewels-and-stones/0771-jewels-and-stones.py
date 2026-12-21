from collections import Counter

class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        
        freq = Counter(stones)
        count = 0
        for i in jewels:
            if i in freq:
                count += freq[i]

        return count