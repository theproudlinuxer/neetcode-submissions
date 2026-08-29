class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)

        dp = [0]*(n+1)
        
        # for i in range()

        maxtot = 0
        def rec(nums, i, total):
            nonlocal maxtot
            # print(i, total)
            maxtot = max(total, maxtot)
            if i>=n:
                return
            # dont rob current, pick next
            rec(nums, i+1, total)
            # rub current, dont pick next
            rec(nums, i+2, total+nums[i])
        
        rec(nums, 0, 0)
        rec(nums, 1, 0)
        
        return maxtot