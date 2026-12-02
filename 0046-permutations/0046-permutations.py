class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        ans=list(permutations(nums))
        return[list(p)for p in ans]