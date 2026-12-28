class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)

        pref = [1] * n
        suff = [1] * n

        for i in range(1, n):
            if nums[i - 1] <= nums[i]:
                pref[i] = pref[i - 1] + 1
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                suff[i] = suff[i + 1] + 1
        
        res = 1
        for i in range(n):
            res = max(res, pref[i])
            res = max(res, suff[i])
            if i > 0:
                res = max(res, pref[i - 1] + 1)
            if i < n - 1:
                res = max(res, suff[i + 1] + 1)

        for i in range(1, n - 1):
            if nums[i - 1] <= nums[i + 1]:
                res = max(res, pref[i - 1] + 1 + suff[i + 1])

        return res