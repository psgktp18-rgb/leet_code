class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        n = len(asteroids)

        for _ in range(n):
            for i in range(len(asteroids) - 1):
                a = asteroids[i]
                b = asteroids[i+1]

                if a > 0 and b < 0:
                    if a > abs(b):
                        asteroids.pop(i+1)
                    elif a < abs(b):
                        asteroids.pop(i)
                    else:
                        asteroids.pop(i+1)
                        asteroids.pop(i)

                    break

        return asteroids