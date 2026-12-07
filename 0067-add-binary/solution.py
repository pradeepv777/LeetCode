class Solution:
    def addBinary(self, a: str, b: str) -> str:
        sums = sums = int(a, 2) + int(b, 2)
        return bin(sums)[2:]
        