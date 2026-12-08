class Solution:
    def sortedArrayToBST(self, nums: List[int]) -> Optional[TreeNode]:
        # 구간의 가운데 원소를 루트로 삼고 왼쪽 절반과 오른쪽 절반으로 각각 서브트리를 만들면, 양쪽 크기 차이가 1 이하라 높이 균형이 맞는다
        # 시간 복잡도: O(n)
        def build(lo: int, hi: int) -> Optional[TreeNode]:
            # 슬라이싱 대신 인덱스 구간 [lo, hi)를 넘겨 배열 복사를 피한다
            if lo == hi:
                return None
            mid = (lo + hi) // 2
            return TreeNode(nums[mid], build(lo, mid), build(mid + 1, hi))

        return build(0, len(nums))
