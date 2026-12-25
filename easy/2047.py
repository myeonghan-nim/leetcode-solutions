class Solution:
    def countValidWords(self, sentence: str) -> int:
        # 문장 부호는 맨 끝에만 올 수 있으므로 끝의 하나를 먼저 떼어 낸다. 남은 부분은 소문자뿐이거나, 하이픈 하나를 사이에 둔 두 소문자 덩어리여야 한다
        # 시간 복잡도: O(n)
        def is_valid(token: str) -> bool:
            if token[-1] in "!.,":
                token = token[:-1]
            parts = token.split("-")
            if len(parts) == 1:
                # 부호만 있던 토큰은 떼어 낸 뒤 빈 문자열이 되며, 이것도 유효하다
                return token == "" or token.isalpha()
            return len(parts) == 2 and parts[0].isalpha() and parts[1].isalpha()

        return sum(is_valid(token) for token in sentence.split())
