class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        # 빈 조합 하나에서 출발해 숫자를 하나씩 읽으면서, 지금까지 만든 모든 조합 뒤에 그 숫자의 글자를 하나씩 붙여 나간다. n은 len(digits)이다
        # 시간 복잡도: O(n * 4^n)
        if not digits:
            return []  # 아래 반복을 그대로 돌면 ['']가 나오는데, 빈 입력의 정답은 빈 리스트다

        letters = {'2': 'abc', '3': 'def', '4': 'ghi', '5': 'jkl', '6': 'mno', '7': 'pqrs', '8': 'tuv', '9': 'wxyz'}
        combinations = ['']
        for digit in digits:
            combinations = [prefix + letter for prefix in combinations for letter in letters[digit]]
        return combinations
