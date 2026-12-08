class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []

        d = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }

        ans = [""]

        for i in digits:
            temp = []

            for j in ans:
                for k in d[i]:
                    temp.append(j + k)

            ans = temp

        return ans