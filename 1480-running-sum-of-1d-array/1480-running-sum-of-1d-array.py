class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        runningsum=[nums[0]]
        for i in range(1,len(nums)):
            sum=runningsum[i-1]+nums[i]
            runningsum.append(sum)
        return runningsum
        