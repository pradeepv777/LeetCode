class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        res = []
        path = []
        candidates.sort() # group all dupes together
        
        def dfs(i, curr_sum, path):

            if curr_sum == target:
                res.append(path[:])
                return
            if i == len(candidates):
                return
            if curr_sum > target:
                return
            
            path.append(candidates[i])
            dfs(i, curr_sum + candidates[i] , path)

            path.pop()
            # To not include dupes, check next num is not the same 
            while i + 1 < len(candidates) and candidates[i] == candidates[i + 1]:
                i += 1
            dfs(i + 1, curr_sum, path)

        dfs(0, 0,[])
        return res
            
        