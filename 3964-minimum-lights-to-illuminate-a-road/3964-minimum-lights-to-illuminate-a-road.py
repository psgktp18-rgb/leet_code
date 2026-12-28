class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        for i in range(n):
            if lights[i] > 0:
                left = max(0, i - lights[i])
                right = min(n - 1, i + lights[i])

                diff[left] += 1
                diff[right + 1] -= 1

        count = 0
        curr = 0
        covered = -1

        for i in range(n):
            curr += diff[i]

            if curr == 0 and i > covered:
                count += 1
                covered = i + 2

        return count