class Solution:
    def checkValidString(self, s: str) -> bool:
        stack = []
        count = []
        for i in range(len(s)):
            if s[i]== '(':
                stack.append(i)
            if s[i]==')':
                if stack:
                    stack.pop()
                else:
                    if count:
                        count.pop()
                    else:

                        return False
            if s[i] == '*':
                count.append(i)
        while stack:
            if not count:

                return False

            i,j = stack.pop(),count.pop()
            if i>j:
                return False
        return True