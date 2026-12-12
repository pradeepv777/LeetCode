class Solution:
    def myAtoi(self, s: str) -> int:

        n = len(s)
        i = 0
        #1. check for whitespaces (if any)
        while i < n and s[i] == " ":
            i+= 1
        #2. Get the sign in the string
        sign = 1
        if i< n and (s[i] == '-' or s[i] == '+'):
            if s[i] == "-":
                sign = -1
            i += 1
        # 3. Read digits and build the number
        res = 0
        while i < n and s[i].isdigit():
            res = res * 10 + ord(s[i]) - ord('0')
            i += 1
        #4. 
        res *= sign #Put the sign in the string earlier
        return max(-2**31, min(res, 2**31 - 1))
        # Above line ensures res is in 32-bit range


        
        