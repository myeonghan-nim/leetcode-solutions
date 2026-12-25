class Solution:
    def maxRepeating(self, sequence: str, word: str) -> int:
        # repeats[i]는 sequence의 앞 i글자 끝에서 word가 연속으로 반복된 횟수다. 그 자리에서 word가 끝나면 word 길이만큼 앞의 횟수에 1을 더한다
        # 시간 복잡도: O(n * m)
        n, m = len(sequence), len(word)
        repeats = [0] * (n + 1)
        for i in range(m, n + 1):
            if sequence[i - m : i] == word:
                repeats[i] = repeats[i - m] + 1
        return max(repeats)
