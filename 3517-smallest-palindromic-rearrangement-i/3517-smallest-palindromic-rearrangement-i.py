class Solution(object):
    def smallestPalindrome(self, s):
        n = len(s)

        left = ''.join(sorted(s[:n//2]))

        mid = ""
        if n % 2 != 0:
            mid = s[n//2]

        right = left[::-1]

        return left + mid + right