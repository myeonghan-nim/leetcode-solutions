class Solution:
    def checkZeroOnes(self, s: str) -> bool:
        # 같은 글자가 이어지는 길이를 세어 가며 0과 1 각각의 가장 긴 구간을 기록하고 둘을 비교한다
        # 시간 복잡도: O(n)
        longest = {"0": 0, "1": 0}
        run = 0
        for i, ch in enumerate(s):
            run = run + 1 if i > 0 and ch == s[i - 1] else 1
            longest[ch] = max(longest[ch], run)
        return longest["1"] > longest["0"]
