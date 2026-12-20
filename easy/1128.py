class Solution:
    def numEquivDominoPairs(self, dominoes: List[List[int]]) -> int:
        # 도미노를 작은 수가 앞에 오도록 맞춰 같은 모양끼리 묶고, 같은 모양이 나올 때마다 앞서 나온 개수만큼 쌍이 생긴다
        # 시간 복잡도: O(n)
        seen = Counter()
        pairs = 0
        for a, b in dominoes:
            key = (min(a, b), max(a, b))
            pairs += seen[key]
            seen[key] += 1
        return pairs
