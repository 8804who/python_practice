class Solution:
    def mySqrt(self, x: int) -> int:
        for i in range(1, 100000000):
            if i * i > x:
                return i-1