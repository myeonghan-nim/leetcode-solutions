class Solution:
    def countBinarySubstrings(self, s: str) -> int:
        # 같은 글자가 이어진 묶음의 길이를 차례로 보면, 이웃한 두 묶음이 만드는 부분 문자열 수는 두 길이 중 작은 값이다
        # 시간 복잡도: O(n)
        count = 0
        previous_run, current_run = 0, 1
        for i in range(1, len(s)):
            if s[i] == s[i - 1]:
                current_run += 1
            else:
                count += min(previous_run, current_run)
                previous_run, current_run = current_run, 1
        return count + min(previous_run, current_run)
