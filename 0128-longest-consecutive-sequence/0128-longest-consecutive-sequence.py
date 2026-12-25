class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        
        
        lists = set(nums)
        if len(lists) == 0:
            return 0

        maxium = 0
        temp = list()
        for current in lists:
            
            if current - 1 not in lists:
                count = 1

                while current  + 1 in lists:
                    current += 1
                    count += 1
                
                maxium = max(maxium,count)
                
        return maxium