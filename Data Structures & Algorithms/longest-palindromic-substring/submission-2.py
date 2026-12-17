class Solution:
    def longestPalindrome(self, s: str) -> str:
        dp = [] * len(s)
        max_len = 0
        max_retaz = ''
        for i in range(len(s)):
            l = i - 1
            r = i + 1
            dlzka = 1
            retaz = s[i]
            while l > 0 and s[l] == s[i]:
                dlzka += 1
                retaz = s[l] + retaz 
                l -= 1
            while r < len(s) and s[r] == s[i]:
                dlzka += 1
                retaz += s[r]
                r += 1
            while l >= 0 and r < len(s) and s[l] == s[r]:
                dlzka+=2
                retaz = s[l] + retaz + s[r]
                l -=1
                r +=1
            if max_len < dlzka:
                max_len = dlzka
                max_retaz = retaz
        return max_retaz


            

