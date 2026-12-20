class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        #Brute Force
        n=len(nums)
        sum=0
        for i in range(n):
            largest= -math.inf
            smallest= math.inf
            for j in range(i,n):
                largest=max(largest,nums[j])
                smallest=min(smallest,nums[j])
                sum+=largest-smallest
        return sum
        