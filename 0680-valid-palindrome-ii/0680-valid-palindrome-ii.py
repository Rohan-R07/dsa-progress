class Solution:
    def validPalindrome(self, s: str) -> bool:
    
        strList = list(s)

        left = 0
        right = len(s) - 1

        
        count = 0
        while left < right:
     

            if s[left] == s[right]  :
                right -= 1
                left += 1
            else:
                first = s[left + 1:right + 1]
                second = s[left:right]

                return first == first[::-1] or second == second[::-1]

        return True