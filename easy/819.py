import re


class Solution:
    def mostCommonWord(self, paragraph: str, banned: List[str]) -> str:
        # 소문자로 바꾼 문단에서 알파벳 묶음만 단어로 뽑아 세고, 금지 단어를 뺀 가운데 가장 많이 나온 단어를 고른다
        # 시간 복잡도: O(n)
        banned_set = set(banned)
        counts = Counter(word for word in re.findall(r'[a-z]+', paragraph.lower()) if word not in banned_set)
        return counts.most_common(1)[0][0]
