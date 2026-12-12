class Solution:
    def myAtoi(self, s: str) -> int:

        n = len(s)
        i = 0

        while i < n and s[i] == " ":
            i+= 1

        sign = 1
        if i< n and (s[i] == '-' or s[i] == '+'):
            if s[i] == "-":
                sign = -1
            i += 1

        res = 0
        while i < n and s[i].isdigit():
            res = res * 10 + int(s[i])
            i += 1

        res *= sign

        return max(-2**31, min(res, 2**31 - 1))


        
        