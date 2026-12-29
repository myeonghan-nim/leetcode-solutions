class Solution:
    def countSeniors(self, details: List[str]) -> int:
        # 나이는 11번째와 12번째 글자(인덱스 11, 12)에 적혀 있으므로, 그 두 글자를 수로 바꿔 60보다 큰 사람을 센다
        # 시간 복잡도: O(n)
        return sum(int(detail[11:13]) > 60 for detail in details)
