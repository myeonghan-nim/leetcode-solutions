class Solution:
    def duplicateZeros(self, arr: List[int]) -> None:
        # 0을 두 번 쓴 가상의 긴 배열을 떠올리고, 뒤에서부터 원소를 옮기면서 원래 길이 안에 들어오는 칸만 채운다
        # 시간 복잡도: O(n)
        n = len(arr)
        write = n + arr.count(0) - 1  # 가상 배열에서 지금 채울 위치
        for read in range(n - 1, -1, -1):
            if write < n:
                arr[write] = arr[read]
            if arr[read] == 0:
                write -= 1
                if write < n:
                    arr[write] = 0
            write -= 1
