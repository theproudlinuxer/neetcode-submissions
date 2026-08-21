class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        choices = []

        def perm(steps=0, choice=[]):
            if steps==n:
                choices.append(choice)
                choice = []
                return
            if len(choices)>2**n:
                return
            try:
                perm(steps+1, choice)
                perm(steps+1, choice+[nums[steps]])
            except Exception as e:
                print(steps,nums[steps], choice)
                raise e
        
        perm()

        return choices