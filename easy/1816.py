class Solution:
    def truncateSentence(self, s: str, k: int) -> str:
        # 문장을 단어로 나눠 앞의 k개만 다시 공백으로 이어 붙인다
        # 시간 복잡도: O(n)
        return " ".join(s.split()[:k])
