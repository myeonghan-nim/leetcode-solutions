class Solution:
    def canFormArray(self, arr: List[int], pieces: List[List[int]]) -> bool:
        # 값이 모두 다르므로 조각을 첫 값으로 바로 찾을 수 있다. arr의 현재 자리에서 시작하는 조각을 찾아 통째로 일치하면 그 길이만큼 건너뛴다
        # 시간 복잡도: O(n)
        piece_by_first = {piece[0]: piece for piece in pieces}
        i = 0
        while i < len(arr):
            piece = piece_by_first.get(arr[i])
            if piece is None or arr[i : i + len(piece)] != piece:
                return False
            i += len(piece)
        return True
