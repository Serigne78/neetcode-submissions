class Solution:
    def longestPalindrome(self, s: str) -> int:
        comp = {}
        for i in range(len(s)):
            if s[i] in comp:
                comp[s[i]] += 1
            else:
                comp[s[i]] = 1
        
        # La suite :
        res = 0
        impair = False
        
        for lettre in comp:
            if comp[lettre] % 2 == 0:
                res += comp[lettre]
            else:
                res += comp[lettre] - 1
                impair = True
                
        if impair:
            res += 1
            
        return res
