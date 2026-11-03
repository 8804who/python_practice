class Solution:
    def nthUglyNumber(self, n: int) -> int:
        primes = [2, 3, 5]
        prime_cursors = [0] * len(primes)

        answer = [1]

        for i in range(n-1):
            nxt = 1e10
            idxs = []
            for j in range(len(primes)):
                if nxt > primes[j] * answer[prime_cursors[j]]:
                    nxt = primes[j] * answer[prime_cursors[j]]
                    idxs = [j]
                elif nxt == primes[j] * answer[prime_cursors[j]]:
                    idxs.append(j)
            for idx in idxs:
                prime_cursors[idx]+=1
            answer.append(nxt)

        return answer[-1]