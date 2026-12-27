class Solution:
    def haveConflict(self, event1: List[str], event2: List[str]) -> bool:
        # 두 구간은 서로 상대가 끝나기 전에 시작하면 겹친다. "HH:MM" 형식은 문자열 그대로 비교해도 시각 순서와 같다
        # 시간 복잡도: O(1)
        return event1[0] <= event2[1] and event2[0] <= event1[1]
