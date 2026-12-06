class Solution:
    def findSubstring(self, s: str, words: List[str]) -> List[int]:
        # 시작 위치를 단어 길이로 나눈 나머지별로 따로 본다. 나머지 하나 안에서는 s를 단어 길이씩 끊어 읽으며 창을 밀 수 있어서, 창 안의 단어 개수표를 단어 하나씩 넣고 빼며 갱신한다
        # 시간 복잡도: O(n * w), n = len(s), w = 단어 길이
        word_length = len(words[0])
        total_length = word_length * len(words)
        needed = Counter(words)

        result = []
        for offset in range(word_length):
            window = Counter()
            left = offset
            for right in range(offset, len(s) - word_length + 1, word_length):
                word = s[right : right + word_length]
                if word not in needed:
                    # 이 단어를 품은 창은 답이 될 수 없으므로 창을 비우고 그다음 칸에서 다시 시작한다
                    window.clear()
                    left = right + word_length
                    continue

                window[word] += 1
                while window[word] > needed[word]:
                    window[s[left : left + word_length]] -= 1
                    left += word_length

                # 창 안의 어떤 단어도 필요한 개수를 넘지 않으므로, 길이만 맞으면 개수표도 정확히 같다
                if right + word_length - left == total_length:
                    result.append(left)

        return result
