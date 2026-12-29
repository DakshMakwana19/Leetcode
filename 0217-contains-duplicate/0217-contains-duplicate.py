class Solution(object):
    def containsDuplicate(self, nums):
        o=len(nums)
        set_n=set(nums)
        if o>len(set_n):
            return True
        else:
            return False
        