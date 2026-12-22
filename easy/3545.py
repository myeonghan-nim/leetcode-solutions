class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        # 글자 종류를 k개만 남기려면 많이 나온 종류 k개를 남기고 나머지 종류를 통째로 지울 때 가장 적게 지운다
        # 시간 복잡도: O(n)
        counts = sorted(Counter(s).values(), reverse=True)
        return sum(counts[k:])
