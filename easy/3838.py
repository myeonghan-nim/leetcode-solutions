class Solution:
    def mapWordWeights(self, words: List[str], weights: List[int]) -> str:
        # 단어마다 글자의 무게를 더해 26으로 나눈 나머지를 구하고, 그만큼 'z'에서 거꾸로 센 글자로 바꾼다. L은 모든 단어의 길이 합이다
        # 시간 복잡도: O(L)
        mapped = []
        for word in words:
            weight = sum(weights[ord(char) - ord("a")] for char in word)
            mapped.append(chr(ord("z") - weight % 26))
        return "".join(mapped)
