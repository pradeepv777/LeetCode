class Solution:
    def addBinary(self, a: str, b: str) -> str:
        sums = int(a, 2) + int(b, 2) # Only 0, 1 considered instead of (0 - 9)
        return bin(sums)[2:] # convert the int(sum) to binary 
        