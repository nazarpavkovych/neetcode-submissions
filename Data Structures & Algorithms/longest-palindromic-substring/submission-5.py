class Solution:
    def longestPalindrome(self, s: str) -> str:
        max_len = 0
        max_l = -1
        max_r = -1
        for i in range(len(s)):
            l = i -1
            r = i +1
            dlzka = 1
            if max_len < dlzka:
                max_len = dlzka
                max_l = i
                max_r = i
            while l >= 0 and s[l] == s[i]:
                dlzka += 1

                l -= 1

            while r < len(s) and s[r] == s[i]:
                dlzka += 1

                r += 1

            while l >= 0 and r < len(s) and s[l] == s[r]:
                dlzka+=2
                l -=1
                r +=1
            if max_len < dlzka:
                max_len = dlzka
                max_l = l + 1
                max_r = r - 1
        return s[max_l:max_r+1]


            

