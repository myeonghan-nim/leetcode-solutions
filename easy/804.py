class Solution:
    def uniqueMorseRepresentations(self, words: List[str]) -> int:
        # 단어마다 글자를 모스 부호로 바꿔 이어 붙이고, 서로 다른 결과의 개수를 집합으로 센다. L은 단어 길이의 합이다
        # 시간 복잡도: O(L)
        morse = [
            ".-",
            "-...",
            "-.-.",
            "-..",
            ".",
            "..-.",
            "--.",
            "....",
            "..",
            ".---",
            "-.-",
            ".-..",
            "--",
            "-.",
            "---",
            ".--.",
            "--.-",
            ".-.",
            "...",
            "-",
            "..-",
            "...-",
            ".--",
            "-..-",
            "-.--",
            "--..",
        ]
        return len({''.join(morse[ord(char) - ord('a')] for char in word) for word in words})
