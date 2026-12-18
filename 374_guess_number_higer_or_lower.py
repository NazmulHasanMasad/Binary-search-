class Solution:
    def guessNumber(self, n: int) -> int:
        l,r=1,n

        while True:
            m=(l+r)//2
            res=guess(m)
            if res==1:
                l=m+1
            elif res==-1:
                r=m-1
            else:
                return m