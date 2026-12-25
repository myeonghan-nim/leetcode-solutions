class Solution:
    def countVowelSubstrings(self, word: str) -> int:
        # 모음만 이어지는 구간 안에서 각 모음이 마지막으로 나온 자리를 기억한다. i에서 끝나는 부분 문자열은 다섯 모음의 마지막 자리 중 가장 앞선 자리 이전에서 시작해야 다섯 모음을 모두 담는다
        # 시간 복잡도: O(n)
        last_seen = {}
        run_start = 0
        count = 0
        for i, ch in enumerate(word):
            if ch not in "aeiou":
                last_seen.clear()
                run_start = i + 1
                continue
            last_seen[ch] = i
            if len(last_seen) == 5:
                count += min(last_seen.values()) - run_start + 1
        return count
