class Solution:
    def partition(self, s: str) -> List[List[str]]:
        ans = []

        def solve(s, path):
            if s == "":
                ans.append(path)
                return

            for i in range(1, len(s) + 1):
                sub = s[:i]

                if sub == sub[::-1]:
                    solve(s[i:], path + [sub])

        solve(s, [])
        return ans