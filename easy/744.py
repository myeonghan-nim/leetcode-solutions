class Solution:
    def nextGreatestLetter(self, letters: List[str], target: str) -> str:
        # 정렬된 letters에서 target보다 큰 첫 위치를 이진 탐색으로 찾고, 끝을 넘으면 맨 앞 글자로 돌아간다
        # 시간 복잡도: O(log n)
        return letters[bisect_right(letters, target) % len(letters)]
