class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        lab=math.lcm(a,b)
        lbc=math.lcm(b,c)
        lac=math.lcm(a,c)
        labc=math.lcm(lab,c)

        def countUglyNo(x:int):
            return (x//a+x//b+x//c-x//lab-x//lbc-x//lac+x//labc)
        
        l, r = 1, 2 * 10**9
        while l<r:
            mid=(l+r)//2
            if countUglyNo(mid)>=n:
                r=mid
            else:
                l=mid+1
        return l
        