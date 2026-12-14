class Solution:
    def findRepeatedDnaSequences(self, s: str) -> list[str]:
        f = {}
        k = 10
        arr = []

        for i in range(len(s)-k+1):
            n = s[i:i+k]

            if n in f:
                f[n] += 1
            else:
                f[n] = 1

        for i in f:
            if f[i] > 1:
                arr.append(i)

        return arr