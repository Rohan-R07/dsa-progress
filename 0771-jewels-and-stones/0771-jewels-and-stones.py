from collections import Counter

class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        
        freq = Counter(stones)
        count = 0
        for char in jewels:
            if char in freq:
                count += freq[char]

        return count