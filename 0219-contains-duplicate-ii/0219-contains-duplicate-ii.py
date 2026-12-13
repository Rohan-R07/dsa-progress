class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        
        #OPTIMIZED APPROACH
        
        seen = dict()

        for index,value in enumerate(nums):
            if value in seen:
                j = seen[value]

                if index != j and abs(index-j) <= k:
                    return True

            
            seen[value] = index
        

        return False

    

        # FIRST APPROACH

        # for i in range(len(nums)):
        #     for j in range(len(nums)):

        #         if i != j and nums[i] == nums[j] and abs(i-j) <= k:
        #             return True


        # return False