class Solution:
    def areOccurrencesEqual(self, s: str) -> bool:
        # 글자마다 나온 횟수를 센 뒤, 그 횟수들이 한 가지 값뿐인지 확인한다
        # 시간 복잡도: O(n)
        return len(set(Counter(s).values())) == 1
