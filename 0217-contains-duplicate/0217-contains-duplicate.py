class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        dc={}
        for i in range(len(nums)):
            if nums[i] in dc:
                return True
            else:
                dc[nums[i]]=1
        return False


            
        