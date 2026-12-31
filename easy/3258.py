class Solution:
    def countKConstraintSubstrings(self, s: str, k: int) -> int:
        # 조건을 만족하는 문자열은 앞을 잘라내도 만족한다. 오른쪽 끝마다 조건에 맞는 가장 긴 구간을 찾으면, 그 길이가 거기서 끝나는 부분 문자열의 개수다
        # 시간 복잡도: O(n)
        counts = {"0": 0, "1": 0}
        total = left = 0
        for right, char in enumerate(s):
            counts[char] += 1
            while counts["0"] > k and counts["1"] > k:
                counts[s[left]] -= 1
                left += 1
            total += right - left + 1
        return total
