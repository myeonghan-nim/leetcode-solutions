class Solution:
    def generateTag(self, caption: str) -> str:
        # 모든 단어의 첫 글자만 대문자로 바꿔 이은 뒤, 맨 앞 글자를 소문자로 되돌린다. "#"까지 합쳐 100글자에서 자른다
        # 시간 복잡도: O(n)
        joined = "".join(word.capitalize() for word in caption.split())
        # 공백뿐인 caption은 joined가 비므로, 오류가 나지 않게 joined[0] 대신 joined[:1]을 쓴다
        return ("#" + joined[:1].lower() + joined[1:])[:100]
