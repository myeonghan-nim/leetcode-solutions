class Solution:
    def maxPalindromes(self, s: str, k: int) -> int:
        # 더 긴 회문은 양 끝을 깎아 길이 k나 k + 1로 줄일 수 있으므로 이 두 길이만 본다. 왼쪽부터 훑으며 직전에 고른 구간과 겹치지 않는 회문을 찾는 대로 고르면 가장 일찍 끝나는 것을 고르는 셈이다
        # 시간 복잡도: O(n·k)
        n, count, end = len(s), 0, -1
        for i in range(n):
            for lo, hi in ((i, i + k - 1), (i, i + k)):
                if hi >= n or lo <= end:
                    continue
                if all(s[lo + j] == s[hi - j] for j in range((hi - lo + 1) // 2)):
                    count += 1
                    end = hi
                    break
        return count
