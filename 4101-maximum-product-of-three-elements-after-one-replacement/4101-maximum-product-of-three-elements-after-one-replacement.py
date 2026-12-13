class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        mx1=0
        mx2=0
        for x in nums:
            x=abs(x)
            if x>mx1:
                mx2=mx1
                mx1=x
            elif x>mx2:
                mx2=x
        return mx1*mx2*10**5
        