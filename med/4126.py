class Solution:
    def countValidStrings(self, n: int, k: int) -> int:
        # 인덱스를 k로 나눈 나머지가 같은 칸끼리만 서로 제약을 건다. 이렇게 묶인 줄은 min(n, k)개이고, 줄마다 첫 글자는 26가지, 그 뒤 글자는 바로 앞 글자만 피하면 되어 25가지다
        # 시간 복잡도: O(log n)
        MOD = 10**9 + 7
        chains = min(n, k)
        return pow(26, chains, MOD) * pow(25, n - chains, MOD) % MOD
