class Solution:
    def minMoves(self, nums: list[int]) -> int:
        n = len(nums)

        # nums.sort()
        # res = 0
        # for i in range(n - 1, 0, -1):
        #     res += (nums[i] - nums[0])
        # return res

        return sum(nums) - min(nums) * n