class Solution:
    def getLongestSubsequence(self, words: List[str], groups: List[int]) -> List[str]:
        # 같은 값이 이어지는 구간에서는 한 단어만 고를 수 있으므로, 구간마다 첫 단어를 고르면 가장 길다. 바로 앞과 값이 다른 자리가 구간의 시작이다
        # 시간 복잡도: O(n)
        return [word for i, word in enumerate(words) if i == 0 or groups[i] != groups[i - 1]]
