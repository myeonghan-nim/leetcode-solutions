class Solution:
    def validMountainArray(self, arr: List[int]) -> bool:
        # 앞에서부터 올라갈 수 있는 데까지 오르고 이어서 내려갈 수 있는 데까지 내려가, 양쪽 모두 움직였고 끝에 닿았는지 확인한다
        # 시간 복잡도: O(n)
        n = len(arr)
        i = 0
        while i + 1 < n and arr[i] < arr[i + 1]:
            i += 1
        peak = i
        while i + 1 < n and arr[i] > arr[i + 1]:
            i += 1
        return 0 < peak < n - 1 and i == n - 1
