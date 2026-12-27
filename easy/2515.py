class Solution:
    def closestTarget(self, words: List[str], target: str, startIndex: int) -> int:
        # target이 있는 자리마다 시작 자리와의 인덱스 차이 d를 구한다. 원형이라 반대 방향으로는 n - d걸음이므로 둘 중 작은 값이 그 자리까지의 거리다. L은 모든 단어 길이의 합이다
        # 시간 복잡도: O(L)
        n = len(words)
        distances = [min(abs(i - startIndex), n - abs(i - startIndex)) for i, word in enumerate(words) if word == target]
        return min(distances, default=-1)
