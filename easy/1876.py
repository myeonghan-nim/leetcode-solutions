class Solution:
    def countGoodSubstrings(self, s: str) -> int:
        # 길이 3인 구간을 한 칸씩 옮겨 가며 세 글자가 모두 다른 구간을 센다
        # 시간 복잡도: O(n)
        return sum(len(set(s[i : i + 3])) == 3 for i in range(len(s) - 2))
