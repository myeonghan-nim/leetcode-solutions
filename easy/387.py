class Solution:
    def firstUniqChar(self, s: str) -> int:
        # 글자마다 등장 횟수를 먼저 센 뒤, 앞에서부터 훑으며 횟수가 1인 첫 글자의 위치를 돌려준다
        # 시간 복잡도: O(n)
        count = Counter(s)
        return next((i for i, ch in enumerate(s) if count[ch] == 1), -1)
