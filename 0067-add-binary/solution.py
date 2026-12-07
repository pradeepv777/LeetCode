class Solution:
    def addBinary(self, a: str, b: str) -> str:
        
        return bin(int(a, 2) + int(b, 2))[2:] # Only 0, 1 considered instead of (0 - 9)
         
        