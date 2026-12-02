class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        res = []
        path = []

        def dfs(opened, closed):
            if opened == closed == n:
                res.append("".join(path[:]))
                return

            if opened < n:
                path.append("(") 
                dfs(opened + 1, closed)
                path.pop()

            if closed < opened:
                path.append(")")
                dfs(opened, closed + 1)
                path.pop()

        dfs(0 , 0)
        return res
            
