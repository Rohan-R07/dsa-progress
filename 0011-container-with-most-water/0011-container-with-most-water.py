class Solution:
    def maxArea(self, height: List[int]) -> int:

        
        n = len(height)
    
        left = 0
        right = len(height)-1
        temp = 0
        while left < right:

            area = min(height[left],height[right]) * (right-left)
            if  area > temp:
                temp = area

            
            if height[left] < height[right]:
                left += 1

            else:
                right -= 1

        return temp











        # newSet = list(set(height))
        # first = newSet[0]
        # second = 0

        # for i in range(len(newSet)):

        #     if newSet[i] > first:
        #         second = first
        #         first = newSet[i]


        #     elif newSet[i] > second and newSet[i] != first:
        #         second = newSet[i]

        # print(first,second)
        # if second == 0:
        #     return first * first
        
        # if first > second and second != 0 :
        #     return frist