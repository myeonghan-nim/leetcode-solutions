class Solution:
    def decode(self, encoded: List[int], first: int) -> List[int]:
        # encoded[i] = arr[i] XOR arr[i + 1]이므로, 양쪽에 arr[i]를 XOR하면 arr[i + 1] = arr[i] XOR encoded[i]가 된다. 첫 값부터 차례로 복원한다
        # 시간 복잡도: O(n)
        arr = [first]
        for num in encoded:
            arr.append(arr[-1] ^ num)
        return arr
