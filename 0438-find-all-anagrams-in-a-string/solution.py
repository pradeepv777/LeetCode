class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:

        s_map = Counter() # Slding Window Approach
        p_map = Counter(p)
        res = []

        for i in range(len(s)):
            s_map[s[i]] += 1 # Add s - chars from right

            if i >= len(p): # if window size exceed p length, shrink it
                left = s[i - len(p)]
                s_map[left] -= 1

                if s_map[left] == 0: # If count of word reaches 0, del it
                    del s_map[left]

            if s_map == p_map: # if both maps match, append index
                res.append(i - len(p) + 1)

        return res
              

        