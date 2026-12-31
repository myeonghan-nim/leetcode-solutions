class Solution:
    def maximumLengthSubstring(self, s: str) -> int:
        # 오른쪽 끝을 한 칸씩 늘리다가 방금 넣은 글자가 세 번이 되면, 두 번이 될 때까지 왼쪽 끝을 당긴다
        # 시간 복잡도: O(n)
        counts = Counter()
        longest = left = 0
        for right, char in enumerate(s):
            counts[char] += 1
            while counts[char] > 2:
                counts[s[left]] -= 1
                left += 1
            longest = max(longest, right - left + 1)
        return longest
