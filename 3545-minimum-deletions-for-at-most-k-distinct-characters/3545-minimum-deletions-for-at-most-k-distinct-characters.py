from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = Counter(s)
        arr = sorted(freq.values())
        ans = 0

        for i in range(len(arr) - k):
            ans += arr[i]

        return ans