class Solution:
    def countTime(self, time: str) -> int:
        # 시와 분은 서로 영향을 주지 않으므로, 가능한 시(0부터 23)와 분(0부터 59) 가운데 패턴에 맞는 것의 수를 따로 세어 곱한다
        # 시간 복잡도: O(1)
        def count_matches(pattern: str, limit: int) -> int:
            count = 0
            for value in range(limit):
                digits = f"{value:02d}"
                if pattern[0] in ("?", digits[0]) and pattern[1] in ("?", digits[1]):
                    count += 1
            return count

        return count_matches(time[:2], 24) * count_matches(time[3:], 60)
