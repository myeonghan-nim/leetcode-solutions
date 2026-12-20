class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        # nums2를 단조 감소 스택으로 훑어, 더 큰 값이 나올 때 스택에서 꺼낸 값들의 다음 큰 원소를 기록한다
        # 시간 복잡도: O(m + n)
        next_greater = {}
        stack = []
        for num in nums2:
            while stack and stack[-1] < num:
                next_greater[stack.pop()] = num
            stack.append(num)
        return [next_greater.get(num, -1) for num in nums1]
