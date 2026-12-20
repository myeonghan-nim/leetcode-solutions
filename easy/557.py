class Solution:
    def reverseWords(self, s: str) -> str:
        # 공백 하나를 기준으로 나눠 단어마다 뒤집은 뒤 같은 공백으로 다시 잇는다
        # 시간 복잡도: O(n)
        return " ".join(word[::-1] for word in s.split(" "))
