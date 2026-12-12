class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums = [abs(i) for i in nums]
        nums.sort()

        return nums[-1] * nums[-2] * 100000