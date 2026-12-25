class Solution:
    def numOfStrings(self, patterns: List[str], word: str) -> int:
        # 패턴마다 word 안에 부분 문자열로 들어 있는지 확인해 센다. m은 word의 길이, L은 패턴의 최대 길이다
        # 시간 복잡도: O(n * m * L)
        return sum(pattern in word for pattern in patterns)
