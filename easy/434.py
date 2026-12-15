class Solution:
    def countSegments(self, s: str) -> int:
        # 인자 없는 split은 연속된 공백을 하나로 보고 앞뒤 공백도 버리므로, 나뉜 조각 수가 곧 구간 수다
        # 시간 복잡도: O(n)
        return len(s.split())
