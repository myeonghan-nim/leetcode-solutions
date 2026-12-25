class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        # ch가 처음 나오는 자리까지를 뒤집고 나머지를 그대로 붙인다. ch가 없으면 find가 -1을 돌려줘 뒤집을 구간의 길이가 0이 된다
        # 시간 복잡도: O(n)
        end = word.find(ch) + 1
        return word[:end][::-1] + word[end:]
