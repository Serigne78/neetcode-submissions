class Solution:
    def longestPalindrome(self, s: str) -> int:
        compt = {}
        for i in s:
            if i in compt:
                compt[i] += 1
            else:
                compt[i] = 1

        res = 0
        impair = False
        for key, value in compt.items():
            res += (value // 2) * 2      # lettres utilisées par les paires
            if value % 2 == 1:
                impair = True            # au moins une lettre peut aller au milieu

        if impair:
            res += 1
        return res