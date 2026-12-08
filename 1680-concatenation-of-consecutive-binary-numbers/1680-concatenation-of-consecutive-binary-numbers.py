class Solution:
    def concatenatedBinary(self, n: int) -> int:
        mod=10**9+7
        z=""
        for i in range(1,n+1):
            z+=bin(i)[2:]
        return int(z,2)%mod
