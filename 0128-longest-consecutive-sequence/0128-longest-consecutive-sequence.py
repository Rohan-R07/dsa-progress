class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        
        
        lists = set(nums)
        # if len(lists) == 1 or len(lists) == 1:
        #     return 0

        maxium = 0
        for current in lists:
            
            if current - 1 not in lists:
                count = 1

                while current + 1 in lists:
                    current += 1
                    count += 1
                maxium = max(maxium,count)

        return maxium

