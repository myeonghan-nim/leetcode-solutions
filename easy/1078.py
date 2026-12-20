class Solution:
    def findOcurrences(self, text: str, first: str, second: str) -> List[str]:
        # 이어진 세 단어를 차례로 보며, 앞 두 단어가 first와 second인 곳의 세 번째 단어를 모은다
        # 시간 복잡도: O(n)
        words = text.split()
        return [words[i + 2] for i in range(len(words) - 2) if words[i] == first and words[i + 1] == second]
