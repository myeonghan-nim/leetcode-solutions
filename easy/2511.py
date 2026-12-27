class Solution:
    def captureForts(self, forts: List[int]) -> int:
        # 0이 아닌 자리만 보며 직전의 0이 아닌 자리를 기억한다. 두 자리의 값이 다르면 한쪽은 내 요새(1), 한쪽은 빈자리(-1)이고 그 사이는 모두 적 요새이므로, 사이의 칸 수가 답의 후보다
        # 시간 복잡도: O(n)
        max_captured = 0
        prev = None
        for i, fort in enumerate(forts):
            if fort != 0:
                if prev is not None and forts[prev] != fort:
                    max_captured = max(max_captured, i - prev - 1)
                prev = i
        return max_captured
