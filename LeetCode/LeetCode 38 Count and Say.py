class Solution:
    def countAndSay(self, n: int) -> str:
        def rle(i):
            if i == 1:
                return "1"
            t = rle(i-1)
            a = ""

            count, num = 0, 0

            for c in t:
                if num != c:
                    a += str(count)+str(num)
                    count = 1
                    num = c
                else:
                    count += 1
            
            return a[2:]+str(count)+str(num)

        return rle(n)