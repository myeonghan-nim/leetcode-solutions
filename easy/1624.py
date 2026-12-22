class Solution:
    def maxLengthBetweenEqualCharacters(self, s: str) -> int:
        # 글자마다 처음 나온 위치를 기억해 두고, 같은 글자가 다시 나오면 그 사이 길이로 최댓값을 고친다
        # 시간 복잡도: O(n)
        first_index = {}
        longest = -1
        for i, char in enumerate(s):
            if char in first_index:
                longest = max(longest, i - first_index[char] - 1)
            else:
                first_index[char] = i
        return longest
