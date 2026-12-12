class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        CountMag = Counter(magazine)
        CountNote = Counter(ransomNote)

        return CountMag >= CountNote
        
        